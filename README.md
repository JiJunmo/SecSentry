# SecSentry 🛡️

SecSentry 是一个基于大语言模型（LLM）与本地语义代码图谱引擎（Atlas）相结合的智能安全审计后台服务引擎。

本项目的首要阶段重点针对 **ArkTS**（鸿蒙生态）语言进行深度适配，采用高可扩展的“多语言插件化”设计，能够直接复用并无缝集成外部已有的安全提取工具（如 `JiJunmo/harmonySecAnalyzer`）。

---

## 🌟 核心特性

- **双轨联调分析架构**：利用大模型（Agent）捕捉每日增量代码的业务意图（外部访问入口 Source 与危险的底层操作 Sink），再结合高速本地图谱引擎（Atlas）进行端到端的物理调用链与数据流追踪。
- **本地极速图谱 (Atlas Engine)**：基于 Tree-sitter，完全舍弃了传统 SAST 引擎繁重的编译步骤，瞬间建立全局符号调用图谱，并通过 MCP (Model Context Protocol) 接口原生对接 Agent。
- **高可扩展插件系统**：独立的 `LanguagePlugin` 抽象基类隔离了具体语言的解析逻辑。目前主打 `ArkTSPlugin`，未来可横向零侵入支持 Java, Python, Go 等主流语言。
- **无人值守自动化**：底层通过 FastAPI 封装接口，并结合 APScheduler 运行后台守护进程，支持自动化的定时代码抓取、图谱重建、调用链审计与报告生成。

---

## 🏗️ 目录架构与说明

```text
SecSentry/
├── main.py                     # Web 后台服务启动入口 (包含 FastAPI API 与 Scheduler 启动)
├── requirements.txt            # Python 环境依赖清单
├── core/
│   ├── engine.py               # 核心调度大脑：负责联动多语言插件、Atlas 引擎与 Agent
│   ├── scheduler.py            # 定时任务触发器：管理每日定时的代码拉取及审计任务
│   └── report_aggregator.py    # 审计报告聚合器：合并漏洞证据与修复建议
├── languages/
│   ├── base_plugin.py          # 多语言安全扫描抽象基类
│   └── arkts/
│       ├── scanner_adapter.py  # ArkTS 专属语言解析器适配器
│       └── harmonySecAnalyzer/ # [Submodule] 复用外部成熟的提取逻辑及 Prompt 技能
├── agent/
│   └── validator_agent.py      # LLM Validator：执行安全链条二次语义复核，剔除死代码及误报
└── test_run.py                 # (Demo) 用于在本地快速验证数据流向与引擎连通性的测试脚本
```

---

## 🚀 快速开始

### 1. 环境准备与依赖安装

请确保当前环境已安装 `Python 3.10+`，并在项目根目录下执行依赖安装：

```bash
pip install -r requirements.txt
```

*(可选)* 若要开启完整的 ArkTS 检测能力，请确保宿主机安装了 Atlas CLI。

### 2. 初始化复用子模块 (ArkTS 插件)

ArkTS 插件依赖 `JiJunmo/harmonySecAnalyzer` 提供的特征提取脚手架。请通过子模块命令拉取并初始化它：

```bash
cd languages/arkts
git submodule add https://github.com/JiJunmo/harmonySecAnalyzer.git
git submodule update --init --recursive
cd ../../
```

### 3. 启动并测试服务

启动 SecSentry 的守护服务：

```bash
python main.py
```

服务运行后，终端将输出 `[Scheduler] APScheduler started.`，引擎默认将会在每天凌晨 `2:00` 自动触发扫描流程。

如果您想立刻验证架构和业务逻辑的连通性，可以调用测试用的触发接口：

```bash
curl -X POST http://127.0.0.1:8000/trigger
```

---

## 🤝 后续维护与扩展

为了支持更多编程语言的代码仓监控，开发者只需在 `languages/` 下新建类似于 `java/scanner_adapter.py` 的目录文件，实现 `LanguagePlugin` 基类的 `extract_sources()` 和 `extract_sinks()` 接口，而无需改动核心的 `AtlasEngine` 和 Agent 校验部分。
