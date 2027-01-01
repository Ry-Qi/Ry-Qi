<a href="https://github.com/Ry-Qi/KV"><img src="./profile/hero.svg" width="100%" alt="Ryan Qi · C++ / Go · 后端系统与 AI 基础设施 · 查看 KV 存储引擎"></a>

**成都理工大学 · 软件工程 · 2027 届本科**　 [技术博客](https://blog.csdn.net/xunyiovo?type=blog) · [力扣](https://leetcode.cn/u/xun-yi-cm/) · [全部仓库](https://github.com/Ry-Qi?tab=repositories)

你好，我是 **Ryan Qi**。我用 C++ 写存储引擎和在线推理服务，用 Go 做多模型网关。实习期间，我在唯品会优化搜索推理，在三菱电机自动化开发车载界面，在字节跳动做移动端自动化测试。

[实习经历](#实习经历)　·　[代表项目](#代表项目)　·　[源码与设计笔记](#源码与设计笔记)　·　[技术与学习](#技术与学习)　·　[开发与写作](#开发与写作)

## 实习经历

| 团队与时间 | 我做的工作 |
| :--- | :--- |
| **唯品会** · C++ 开发<br>2026.07 – 2026.11 | 为搜索、推荐和广告共用的预估平台接入 Redis 向量缓存，非个性化查询的线上缓存命中率约 **90%**。 |
| **三菱电机自动化** · C++ 开发<br>2026.03 – 2026.05 | 开发 Qt 车载故障展示模块，从版本对比图中提取共性改动，编写脚本批量转换 **8,000+** 个界面。 |
| **字节跳动** · 测试开发<br>2025.10 – 2026.01 | 在今日头条 QA 团队负责悟空浏览器短剧、影视、网盘回归。参与双端 UI 自动化建设，维护 **1,700+** 条用例，稳定自动化比例超过 **90%**。 |

<details>
<summary><b>唯品会</b> · 如何降低重复推理开销，保留截断前的候选分数</summary>

同一条非个性化查询会反复触发向量推理。我把查询向量存进 Redis，让后续请求直接复用推理结果，减少 GPU 重复计算。

粗排截断后，落选商品的原始分数无法从后续样本中还原。我在截断前增加全量采样分支，把约 **3 万个候选商品**的粗排分数异步写入 Kafka，再用自己写的 Protobuf 解码工具和 SQL 核对线上样本。

我也参与了检索与特征协议的设计评审，独立完成协议开发、打包和交付，并为各阶段商品数量、推理动态库版本建立监控，方便定位灰度发布期间的异常。

</details>

<details>
<summary><b>三菱电机自动化</b> · 从车辆故障事件到 Qt 界面</summary>

我在三菱电机自动化有限公司的图形团队负责异常事件解析、告警分级、历史记录查询和故障恢复状态更新。通过 Qt 信号与槽，把车辆子系统的状态变化同步到界面，实时展示胎压、电量和充电状态。

多个业务页面需要按同一套视觉规范改版。我对照新旧版本截图，提取重复出现的控件和样式变更，把能统一处理的规则写进批处理脚本，结合 Qt 与 QSS 完成界面迁移。

</details>

<details>
<summary><b>字节跳动</b> · 怎样判断一段视频真的在播放</summary>

一次点击成功，只能证明按钮收到了操作。视频是否开始播放，还要观察播放器状态和画面变化。我把账号依赖、前置状态构造、播放控件和画面变化的组合断言整理成用例编写与维护指南。

在版本迭代和全量回归中，我跟进缺陷从发现到验证的过程，按业务模块、优先级和自定义标签维护用例集，并在团队内分享如何处理动态页面和不稳定断言。

</details>

## 代表项目

### [KV](https://github.com/Ry-Qi/KV) · 内存键值存储引擎

**个人项目 · 2026.10 – 2026.12**　`C++20` `Linux` `epoll` `RESP2` `CMake`

在我的 GET 压测中，吞吐量达到 **119.2 万次/秒**。我用 `epoll` 分发就绪事件，RESP2 解析器通过 `string_view` 引用接收缓冲区中的参数，响应阶段用 `writev` 聚合写出协议头和数据。

[系统架构图](https://github.com/Ry-Qi/KV/blob/main/docs/redis_cpp_architecture.png) · [快速部署](https://github.com/Ry-Qi/KV#快速部署) · [命令实现](https://github.com/Ry-Qi/KV/blob/main/src/server/command_table.cc)

<details>
<summary>从单机存储到主从复制与故障转移</summary>

- **数据组织**　实现 Dict、SkipList、ListPack、QuickList 和 IntSet，根据对象规模切换底层编码，兼顾小对象的内存占用和大集合的访问效率。
- **扩容成本**　把哈希表迁移拆到多次操作中执行，避免集中搬迁大量键值对。
- **内存回收**　跟踪内存用量，结合惰性删除和定期清理处理过期键。内存紧张时，从采样候选池中按近似 LRU 或 LFU 策略淘汰数据，减少全表扫描。
- **持久化与复制**　用 RDB 快照和分段 AOF 恢复数据。副本断线重连时，根据复制 ID 和偏移量判断能否续传。主节点故障时，Sentinel 选举并协调副本晋升。

</details>

### [LLM Gateway](https://github.com/Ry-Qi/llm_gateway) · 多模型推理网关

**基于 [One API](https://github.com/songquanpeng/one-api) 的网关实践 · 2026.10 – 2027.01**　`Go` `Gin` `GORM` `MySQL` `Redis` `SSE`

网关通过 OpenAI 兼容接口接入 **40+ 个上游**。我重点关注渠道容错和流式计费。在单渠道注入 **20%** 故障的测试中，跨渠道故障转移将接口可用性从 **80% 提升至 99.9%**。

<details>
<summary>模型适配、跨渠道重试与流式计费</summary>

- **协议适配**　用工厂选择适配器，由适配器处理 OpenAI、Claude、Gemini、Bedrock 等上游的请求构造、鉴权、响应和用量字段。
- **路由与容错**　按用户组和模型筛选可用渠道，先按优先级分层，再在同层按权重随机选择。遇到可重试的 429 或 5xx 时，使用原始请求切换渠道。只要已经向客户端发出 SSE 响应头或正文，就停止重试，避免把两条响应流拼在一起。
- **流式计费**　请求开始时预扣额度，逐段解码 SSE 事件并转换为 OpenAI 格式，随到随写。流结束后按实际 Token 用量结算差额。通过进程内缓存、Redis 和异步批量落库降低数据库写入压力。

</details>

### 分布式算法编排与预估引擎

**唯品会 · 2026.07 – 2026.10**　`C++17` `gRPC` `Protobuf` `Bazel` `Redis` `Kafka`

在搜索、推荐和广告的在线排序链路中，我负责请求资源复用、路由配置热更新与多模型分数融合。路由峰值接近 **1 万 QPS**，配置可在秒级生效，同一请求始终使用同一版配置。

<details>
<summary>并发控制、双缓冲配置与多目标打分</summary>

- **过载保护**　用阻塞队列管理定长 Session 对象池，请求结束后回收对象。池容量限制了同时在处理的请求数量，也减少了动态内存分配。
- **配置一致性**　后台线程更新备用配置，准备完成后切换读写槽。请求开始时获取配置快照，后续阶段复用，避免一次请求读取两版路由规则。
- **模型打分**　用策略模式封装 MMoE、DeepX 等模型的输出解析与打分，归并各分片结果后执行多目标分数融合，支持 A/B 实验单独覆盖打分项权重。

</details>

### [Chater](https://github.com/Ry-Qi/chater) · 分布式即时通信系统

`C++` `brpc` `WebSocket` `etcd` `RabbitMQ` `Elasticsearch` `Qt 6`

手机和电脑同时登录时，按用户 ID 只保存一条连接，后登录的设备会挤掉前一台。我把连接管理拆成用户、会话、连接三层，推送时遍历用户的在线会话，断线时只清理对应连接。整个系统包含 **8 个独立服务进程、37 个 RPC 接口**，另有配套的 Qt 桌面客户端。

### [Coral Word](https://github.com/Ry-Qi/coral-word) · 英语单词查询与间隔复习

`Go` `Gin` `gRPC` `MySQL` `Redis` `Elasticsearch`

我把查词和复习接到了一起。多人同时查询同一个生词时，用 `singleflight` 合并请求，避免重复调用大模型。复习时，系统根据熟悉度和连续答对次数安排下一轮，让容易忘的单词多出现几次。

## 源码与设计笔记

| 我在项目里遇到的问题 | 从这里看实现 |
| :--- | :--- |
| 主线程执行命令时，其他连接能否继续收包？ | [KV · 多事件循环与连接交接](https://github.com/Ry-Qi/KV/blob/main/docs/phase7_plan.md) |
| 主节点突然退出，怎样验证副本真的接管了服务？ | [KV · Sentinel 端到端故障测试](https://github.com/Ry-Qi/KV/blob/main/tests/test_sentinel_e2e.py) |
| 手机上线后，怎样让电脑端也收到同一条消息？ | [Chater · 多设备登录与跨端同步](https://github.com/Ry-Qi/chater/blob/master/docs/多设备登录与跨端消息同步.md) |
| 上游请求失败后，网关怎样选择重试渠道？ | [LLM Gateway · 请求转发与重试](https://github.com/Ry-Qi/llm_gateway/blob/main/controller/relay.go) |

还可以看看我的 [Protobuf RPC 框架](https://github.com/Ry-Qi/Quick-Rpc)、[多线程网络服务](https://github.com/Ry-Qi/like-muduo)、[HTML 搜索引擎](https://github.com/Ry-Qi/mini-search-engine) 和 [C++ 多模型聊天助手](https://github.com/Ry-Qi/chat-sdk)。

## 技术与学习

![C++、Go、Python、C、Linux、CMake、MySQL、Redis、Kafka、Qt、Docker、Git、GitHub Actions、Vim](https://skillicons.dev/icons?i=cpp,go,py,c,linux,cmake,mysql,redis,kafka,qt,docker,git,githubactions,vim)

大二自学计算机专业核心课程，大三开始实习。我把 C++、Go、Linux 网络编程和数据结构的学习过程写成了 [40 多篇技术文章](https://blog.csdn.net/xunyiovo?type=blog)，累计约 **3 万次阅读**、**400+ 次收藏**。我还在力扣完成了 **400+** 道题，把解题思路整理在 [LeetCode Solutions](https://github.com/Ry-Qi/leetcode-solutions)。

<details>
<summary><b>成都理工大学</b> · 软件工程本科（2023.09 – 2027.07） · 竞赛、课程与技术方向</summary>

**双一流高校 · 预计 2027 年 7 月毕业**　通过 CET-4、CET-6，获第 18 届程协杯二等奖、CDUT 菁英训练营优秀组员。

| 方向 | 学习与实践 |
| :--- | :--- |
| 语言与并发 | Modern C++ 11–20，智能指针、移动语义、泛型与多线程。Go 的 net/http、Gin、goroutine 与 GC。Python 自动化脚本。 |
| 数据结构与算法 | 哈希表、跳表、搜索树、堆、布隆过滤器，排序、DFS 和 BFS。 |
| 系统与网络 | Linux 进程与线程、epoll、io_uring、写时复制、TCP/IP、HTTPS、RPC、NAT、ARP 与路由。 |
| 数据库与缓存 | MySQL 事务隔离、B+ 树和联合索引。Redis 的 RDB、AOF、哨兵、集群分片及 FIFO、LRU、LFU 淘汰策略。 |
| 工程与 AI 工具 | Git 多仓库协作、CI/CD、灰度发布与线上验证。使用 Codex、Claude Code 辅助开发，探索函数调用、MCP 和 [Agent Skills](https://github.com/Ry-Qi/skills)。 |

**主要课程**　企业级应用开发（优）、C/C++（91）、移动应用开发（88）、面向对象设计（88）、计算机问题求解（86）、Java（85）、数据库（85）。

</details>

## 开发与写作

<p>
  <a href="https://github.com/Ry-Qi?tab=overview"><img src="./profile/stats.svg" alt="Ryan Qi’s GitHub activity" width="49%" /></a>
  <a href="https://github.com/Ry-Qi?tab=repositories"><img src="./profile/top-langs.svg" alt="Languages by repository" width="49%" /></a>
</p>

<p>
  <a href="https://leetcode.cn/u/xun-yi-cm/"><img src="https://stats.justsong.cn/api/leetcode?username=xun-yi-cm&amp;cn=true&amp;theme=light" alt="LeetCode CN · xun-yi-cm" width="49%" /></a>
  <a href="https://blog.csdn.net/xunyiovo?type=blog"><img src="https://stats.justsong.cn/api/csdn?id=xunyiovo&amp;theme=light" alt="CSDN · xunyiovo" width="49%" /></a>
</p>

<details>
<summary><b>更多开源项目与最近更新</b> · GitHub Actions 自动同步</summary>

<!-- repos:start -->

## Top Projects

|Project|Description|Language|
|:--|:--|:--|
|[chater](https://github.com/Ry-Qi/chater)|Distributed chat with group messaging, offline notifications and multi-device sync.|C++|
|[Quick-Rpc](https://github.com/Ry-Qi/Quick-Rpc)|Lightweight RPC framework built on Protocol Buffers.|C++|
|[coral-word](https://github.com/Ry-Qi/coral-word)|English vocabulary trainer that schedules reviews with SM-2.|Go|
|[chat-sdk](https://github.com/Ry-Qi/chat-sdk)|C++ chat assistant that connects to multiple language models.|C++|
|[like-muduo](https://github.com/Ry-Qi/like-muduo)|Multithreaded network server inspired by Muduo.|C++|
|[mini-search-engine](https://github.com/Ry-Qi/mini-search-engine)|Full-text search over HTML documents using forward and inverted indexes.|HTML|
|[llm_gateway](https://github.com/Ry-Qi/llm_gateway)|A gateway for unified multi-vendor, large-scale API calls implemented in Golang.|JavaScript|
|[KV](https://github.com/Ry-Qi/KV)|kv engine by c++|C++|
|[leetcode-solutions](https://github.com/Ry-Qi/leetcode-solutions)|Personal problem-solving approach|Python|
|[skills](https://github.com/Ry-Qi/skills)|My Agent Skills|Shell|

## Recent Updates

|Project|Description|Last Update|
|:--|:--|:--|
|[llm_gateway](https://github.com/Ry-Qi/llm_gateway)|A gateway for unified multi-vendor, large-scale API calls implemented in Golang.|![2027-01-01](https://img.shields.io/badge/2027--01--01-brightgreen?style=flat-square)|
|[KV](https://github.com/Ry-Qi/KV)|kv engine by c++|![2027-01-01](https://img.shields.io/badge/2027--01--01-brightgreen?style=flat-square)|
|[leetcode-solutions](https://github.com/Ry-Qi/leetcode-solutions)|Personal problem-solving approach|![2026-12-27](https://img.shields.io/badge/2026--12--27-brightgreen?style=flat-square)|
|[skills](https://github.com/Ry-Qi/skills)|My Agent Skills|![2026-12-06](https://img.shields.io/badge/2026--12--06-brightgreen?style=flat-square)|
|[chater](https://github.com/Ry-Qi/chater)|Distributed chat with group messaging, offline notifications and multi-device sync.|![2026-10-29](https://img.shields.io/badge/2026--10--29-brightgreen?style=flat-square)|
|[Daily](https://github.com/Ry-Qi/Daily)|Daily-practice|![2026-06-28](https://img.shields.io/badge/2026--06--28-brightgreen?style=flat-square)|
|[pa_server](https://github.com/Ry-Qi/pa_server)|—|![2026-06-20](https://img.shields.io/badge/2026--06--20-brightgreen?style=flat-square)|
|[chat-sdk](https://github.com/Ry-Qi/chat-sdk)|C++ chat assistant that connects to multiple language models.|![2026-05-06](https://img.shields.io/badge/2026--05--06-brightgreen?style=flat-square)|
|[like-muduo](https://github.com/Ry-Qi/like-muduo)|Multithreaded network server inspired by Muduo.|![2026-05-02](https://img.shields.io/badge/2026--05--02-brightgreen?style=flat-square)|
|[Quick-Rpc](https://github.com/Ry-Qi/Quick-Rpc)|Lightweight RPC framework built on Protocol Buffers.|![2026-05-01](https://img.shields.io/badge/2026--05--01-brightgreen?style=flat-square)|

*Last updated on: 2027-01-01 22:20:18 (UTC+8)*

<!-- repos:end -->

</details>
