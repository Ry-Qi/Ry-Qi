# 个人主页维护

直接编辑 README.md 中的统计卡片、账号链接和技能图标。只有 `<!-- repos:start -->` 与 `<!-- repos:end -->` 之间的内容会自动重写。请保留这两个标记。

| GitHub Actions 工作流 | 北京时间 | 内容 |
| --- | --- | --- |
| Update GitHub Stats Cards | 每天 08:00 | 更新 GitHub 统计和语言分布 SVG |
| Update Profile | 每周日 20:00 | 更新项目排名、最近推送日期和数据变更时间 |

统计卡的配置在 `.github/workflows/stats.yml`。GitHub Activity 隐藏等级，展示累计提交、PR、已合并 PR、贡献次数及参与仓库数（含自己的仓库）。Languages by Repository 按包含某种语言的仓库数量计算权重，展示前 8 种语言。一个仓库可以包含多种语言。项目表的 Language 列只显示 GitHub 识别的主要语言。

修改 README.md、update.py 或对应工作流并推送到 master 后，相关工作流也会运行。两个工作流均可在 [Actions](https://github.com/Ry-Qi/Ry-Qi/actions) 中手动运行，使用内置的 GITHUB_TOKEN，写回默认分支。力扣国服与 CSDN 的卡片由 [stats-cards](https://github.com/songquanpeng/stats-cards) 提供，点击卡片即可进入对应主页。

本地使用 Python 3.11+ 运行 `python3 update.py`，无需安装第三方包。默认查询 Ry-Qi 的公开仓库，排除 Fork、主页仓库和没有推送记录的项目。两张表各显示最多 10 项。Top Projects 先按 Star 数降序，同分时优先展示 update.py 中 FEATURED 列出的项目，其余按最近推送时间排序。修改后可用 `git diff README.md` 检查结果。
