"""Refresh only the repository tables in the GitHub profile README."""

import json
import os
import re
from datetime import datetime
from html import escape
from pathlib import Path
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

README = Path(__file__).with_name("README.md")
START = "<!-- repos:start -->"
END = "<!-- repos:end -->"
SHANGHAI = ZoneInfo("Asia/Shanghai")
LIMIT = 10
# Insertion order breaks ties when projects have the same star count.
FEATURED = {
    "chater": "Distributed chat with group messaging, offline notifications and multi-device sync.",
    "Quick-Rpc": "Lightweight RPC framework built on Protocol Buffers.",
    "coral-word": "English vocabulary trainer that schedules reviews with SM-2.",
    "chat-sdk": "C++ chat assistant that connects to multiple language models.",
    "like-muduo": "Multithreaded network server inspired by Muduo.",
    "mini-search-engine": "Full-text search over HTML documents using forward and inverted indexes.",
}


def fetch_repos(username):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "Ry-Qi-profile"}
    if token := os.getenv("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {token}"

    page = 1
    while True:
        url = f"https://api.github.com/users/{username}/repos?type=owner&per_page=100&page={page}"
        with urlopen(Request(url, headers=headers), timeout=20) as response:
            batch = json.load(response)
        if not isinstance(batch, list):
            raise ValueError("Expected a GitHub repository list")
        for repo in batch:
            if repo["fork"] or repo["private"] or repo["name"].lower() == username.lower():
                continue
            if repo["pushed_at"]:
                yield repo
        if len(batch) < 100:
            return
        page += 1


def description(repo):
    text = FEATURED.get(repo["name"]) or repo.get("description") or "—"
    text = " ".join(text.split())
    return re.sub(r"([\\|`*_[\]~])", r"\\\1", escape(text, quote=False))


def render_tables(repos):
    recent = sorted(repos, key=lambda repo: repo["pushed_at"], reverse=True)
    if not recent:
        raise ValueError("No eligible repositories found, keeping the existing README")
    priority = {name: index for index, name in enumerate(FEATURED)}
    top = sorted(recent, key=lambda repo: (
        -repo["stargazers_count"], priority.get(repo["name"], len(priority))
    ))

    def row(repo, value):
        return f"|[{repo['name']}]({repo['html_url']})|{description(repo)}|{value}|"

    lines = ["## Top Projects", "", "|Project|Description|Language|", "|:--|:--|:--|"]
    for repo in top[:LIMIT]:
        lines.append(row(repo, repo.get("language") or "—"))

    lines.extend(["", "## Recent Updates", "", "|Project|Description|Last Update|", "|:--|:--|:--|"])
    for repo in recent[:LIMIT]:
        pushed = datetime.fromisoformat(repo["pushed_at"].replace("Z", "+00:00"))
        date = pushed.astimezone(SHANGHAI).strftime("%Y-%m-%d")
        badge = date.replace("-", "--")
        lines.append(row(repo, f"![{date}](https://img.shields.io/badge/{badge}-brightgreen?style=flat-square)"))
    return "\n".join(lines)


def update_readme(path, repos):
    original = path.read_text(encoding="utf-8")
    before, start, remainder = original.partition(START)
    previous, end, after = remainder.partition(END)
    if not start or not end or START in remainder or END in before or END in after:
        raise ValueError("Expected one ordered pair of repository markers in README.md")
    tables = render_tables(repos)
    # Only change the footer if the displayed data changed.
    if previous.strip().partition("\n\n*Last updated on:")[0] == tables:
        return
    now = datetime.now(SHANGHAI).strftime("%Y-%m-%d %H:%M:%S")
    updated = f"{before}{START}\n\n{tables}\n\n*Last updated on: {now} (UTC+8)*\n\n{END}{after}"
    path.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    owner = os.getenv("GITHUB_USERNAME") or os.getenv("GITHUB_REPOSITORY_OWNER") or "Ry-Qi"
    update_readme(README, fetch_repos(owner))
