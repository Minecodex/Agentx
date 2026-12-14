# Agentx

<div align="center">

[![版本](https://img.shields.io/badge/version-v0.0.6--beta-635bff)](https://github.com/Minecodex/Agentx/releases/tag/agentxctl-v0.0.6-beta)
[![许可证](https://img.shields.io/badge/license-Apache--2.0-blue)](LICENSE)
![Rust](https://img.shields.io/badge/Rust-1.97.1-orange)
![React](https://img.shields.io/badge/React-18-149ECA)
![CLI](https://img.shields.io/badge/CLI-agentxctl-635bff)
![Kubernetes](https://img.shields.io/badge/deploy-Kubernetes-326CE5)

**面向企业的开源 Agent 工作流平台**

在画布上编排和调试工作流，将已发布的版本交付为业务网页、API 或 MCP 工具。

[核心能力](#核心能力) · [快速部署](#快速部署-docker-hub-beta) · [架构](#架构) · [镜像](#已发布镜像) · [开发与测试](#本地开发与测试) · [文档](#文档) · [Releases](https://github.com/Minecodex/Agentx/releases)

</div>

---

## 概述

Agentx 把工作流设计、应用交付和运行分析放在同一个企业工作台。以差旅报销为例，员工在网页上提交费用，工作流检索公司制度并核验票据。缺少发票时，流程暂停并等待员工补交。金额超标时，主管收到审批任务。运营团队可以回看每次调用，把典型案例加入测试集，再比较新旧版本的表现。

> **[v0.0.6-beta](https://github.com/Minecodex/Agentx/releases/tag/agentxctl-v0.0.6-beta) 适合开发和评估。** 本版提供 Windows 和 Linux x64 的 `agentxctl` 及 11 个 Linux AMD64 镜像。历史数据和旧协议可能不兼容，建议使用独立测试集群。完整系统验收、容量、灾备和供应链认证范围见[发布说明](docs/releases/agentxctl-v0.0.6-beta.md)。

## 核心能力

以下截图来自当前桌面门户，使用演示数据。[查看截图场景和数据来源](docs/images/README.md)

### 编排工作流与人工审批

可以拖放节点，也可以在画布内用自然语言创建或修改流程。模型和 Agent 节点能调用已授权的工具与技能。流程能先发出中间消息，等待补充输入或审批，再从检查点继续执行。

每个版本都有自己的画布。编辑器可以调试尚未发布的改动，已发布版本的定义和资源快照保持固定。应用通过部署选择要运行的版本。

![差旅报销工作流画布，按凭据完整性和费用标准分到补充发票、主管复核和自动计算三条路径](docs/images/工作流.png)

### 交付员工使用的业务网页

在应用的「访问界面」中描述表单、交互和结果展示要求。左侧预览使用模拟数据，右侧可继续对话修改同一页面。管理员可以检查源码和编辑差异，再将页面发布到 `/a/{slug}`。员工按应用权限访问。

![应用发布前的模拟预览，左侧是差旅报销表单，右侧是 AI 页面创作对话](docs/images/应用发布.png)

### 通过 MCP、API 与消息渠道接入

同一应用可以发布为 MCP 工具。接入页展示工具名称、服务地址、输入输出结构和客户端配置。外部客户端可以发起调用、查询任务、补充输入和取消任务。需要人工确认的工具操作会进入审批中心。

应用也支持 API Key、Webhook、定时触发、多轮会话，以及钉钉、飞书、企业微信的消息接入和结果回复。

![差旅报销应用的 MCP 接入文档，包含工具地址、发布历史和输入输出字段](docs/images/mcp.png)

### 批量办理和跟踪进度

参数调用型应用可从业务网页或 API 提交批次。每一行单独执行，关闭页面后后台继续处理。管理员在「调用记录」中查看进度、等待项和失败项，可以停止后续派发、取消未结束项，或对符合条件的失败项重新发起批次。

![应用的批次记录，展示业务网页与 API 提交的批次、版本、进度、处理状态和时间](docs/images/批次记录.png)

### 用实际调用改进工作流

从调用记录中选择有代表性的输入和输出，确认参考答案后加入应用测试集。用同一套用例评测输入输出契约一致的多个工作流版本，查看评分、任务完成情况和逐项报告。

![应用的测试与评测页，使用不同测试集比较 v5 和 v6 的评测结果](docs/images/应用评测.png)

### 管理知识、记忆和资源授权

连接 LightRAG 或 RAGFlow，设置可查询的范围，按部门和工作流授权。知识检索节点可以合并多个来源的结果并保留出处，文档和索引由外部知识服务维护。应用还可以按用户身份使用长期记忆。

企业管理员统一管理模型、凭证、MCP 服务、技能、画布插件和沙箱配置。工作流使用运行身份访问资源，跨部门授权可发起会签。

![知识库连接列表，展示多组 LightRAG 和 RAGFlow 连接、启用状态与连接测试入口](docs/images/知识库连接.png)

### 定位运行问题

运行洞察按工作流查看近 14 天的调用量、成功率、成本、错误分布和节点耗时。点击错误分类可进入对应的执行记录，再沿 Trace 查看节点输入、输出和工具调用。

![深色主题的运行洞察页，展示调用趋势、成本、错误分布和节点 P95 耗时](docs/images/运行洞察.png)

## 架构

Agentx 使用 Rust 构建服务端，桌面门户使用 React、TypeScript 和 React Flow。控制面、执行面、可观测面和公共依赖分别由四个 Helm Release 管理，默认部署在三个 Namespace 中。

| 逻辑域 | Helm Release | 物理 Namespace | 主要组件 |
|---|---|---|---|
| Control | `agentx-control` | `agentx-control` | Web Console、Platform Control、可选 Control MySQL |
| Runtime | `agentx-runtime` | `agentx-runtime` | Gateway、Runtime、Worker、Sandbox Manager、可选 MySQL/Redis |
| Observability | `agentx-observability` | `agentx-runtime` | Observability、可选 ClickHouse |
| Dependencies | `agentx-dependencies` | `agentx-deps` | Egress Gateway、local/test Vault 与 MinIO |

**设计原则**
- 核心 Kubernetes 资源只由 Helm 管理
- Kustomize 仅用于可选 Addon 和临时 E2E Fixture
- OpenSandbox 使用官方独立安装流程，Agentx 只验证和接入 Lifecycle API

详细设计见[产品与架构文档](docs/README.md)和[部署手册](deploy/README.md)。

## 快速部署 Docker Hub Beta

### 前置条件

- 对应平台的 `agentxctl` 单文件二进制
- Helm 3、kubectl 和一个可访问且具有默认 StorageClass 的 Kubernetes 集群
- 集群可以拉取 Docker Hub、`cgr.dev`、ingress-nginx 和基础依赖镜像
- OpenSandbox 已独立安装，并可从 Agentx Runtime Namespace 访问

默认 OpenSandbox 地址为 `http://opensandbox.agentx-deps.svc:8080`。如果使用其他地址或主机上的 OpenSandbox，请先按 [OpenSandbox 接入说明](deploy/opensandbox/README.md) 准备自定义 Values，并在安装时传入 `--values`。

### 安装步骤

按操作系统选择下面的单文件。需要 Values 示例时可从 [agentxctl-v0.0.6-beta](https://github.com/Minecodex/Agentx/releases/tag/agentxctl-v0.0.6-beta) 下载完整归档。下载的 `agentxctl` 已包含本版本安装所需的 Chart、Schema 和镜像配置，无需克隆仓库或另行下载安装脚本。

#### Windows x64

[直接下载 `agentxctl-windows-x86_64.exe`](https://github.com/Minecodex/Agentx/releases/download/agentxctl-v0.0.6-beta/agentxctl-windows-x86_64.exe) ([SHA-256](https://github.com/Minecodex/Agentx/releases/download/agentxctl-v0.0.6-beta/agentxctl-windows-x86_64.exe.sha256))

在 PowerShell 中执行以下命令下载、校验并安装。

```powershell
$ErrorActionPreference = 'Stop'
New-Item -ItemType Directory -Force "$HOME\Downloads" | Out-Null
Set-Location $HOME\Downloads
$release = 'https://github.com/Minecodex/Agentx/releases/download/agentxctl-v0.0.6-beta'
$asset = 'agentxctl-windows-x86_64.exe'
Invoke-WebRequest "$release/$asset" -OutFile $asset
Invoke-WebRequest "$release/$asset.sha256" -OutFile "$asset.sha256"
$expected = (Get-Content "$asset.sha256").Split()[0]
if ((Get-FileHash $asset -Algorithm SHA256).Hash -ne $expected) { throw 'SHA-256 校验失败' }
.\agentxctl-windows-x86_64.exe validate
if ($LASTEXITCODE -ne 0) { throw '部署参数校验失败' }
.\agentxctl-windows-x86_64.exe install
```

#### Linux x64

[直接下载 `agentxctl-linux-x86_64`](https://github.com/Minecodex/Agentx/releases/download/agentxctl-v0.0.6-beta/agentxctl-linux-x86_64) ([SHA-256](https://github.com/Minecodex/Agentx/releases/download/agentxctl-v0.0.6-beta/agentxctl-linux-x86_64.sha256))

使用 `curl` 和 `sha256sum` 下载、校验并安装。

```bash
(
set -eu
mkdir -p ~/Downloads
cd ~/Downloads
release='https://github.com/Minecodex/Agentx/releases/download/agentxctl-v0.0.6-beta'
curl -fL --retry 3 "$release/agentxctl-linux-x86_64" -o agentxctl-linux-x86_64 &&
curl -fL --retry 3 "$release/agentxctl-linux-x86_64.sha256" -o agentxctl-linux-x86_64.sha256 &&
sha256sum --check agentxctl-linux-x86_64.sha256 &&
chmod +x agentxctl-linux-x86_64 &&
./agentxctl-linux-x86_64 validate &&
./agentxctl-linux-x86_64 install
)
```

### 安装说明

不传 `--values` 时，`agentxctl 0.0.6-beta` 使用内嵌的 [Docker Hub Beta 配置](deploy/values/dockerhub-beta.yaml)。安装会检查集群并准备 Namespace 和 Secret，依次部署 ingress-nginx、公共依赖和各业务组件，完成数据库初始化与健康检查。每次 Helm 发布使用 `--atomic --wait --wait-for-jobs`。

升级前请备份数据并在独立环境验证兼容性。下载并校验新版本 CLI 后，使用 `upgrade` 升级。旧 CLI 和自定义 Values 中的镜像标签不会自动更新。

### 验证与访问

查看状态和运行 Doctor：

```bash
./agentxctl-linux-x86_64 status --output json
./agentxctl-linux-x86_64 doctor
```

Windows 使用相同子命令，将二进制名称替换为 `.\agentxctl-windows-x86_64.exe` 即可。

通过端口转发访问 Web Console、完成公司初始化：

```bash
kubectl -n agentx-control port-forward service/web-console 18081:8080
```

打开 `http://127.0.0.1:18081`，按页面提示完成公司初始化。应用调试和对话还需要浏览器能访问部署配置中的 Runtime 地址；仅转发门户不能验证完整执行链路。

本地 HTTPS 部署使用 `https://agentx.localhost` 与 `https://run.agentx.localhost`。两个域名都需要解析到可达入口，并信任 Ingress 所用 CA；门户能打开时，Runtime 请求仍可能被浏览器单独拦截。Docker Desktop 双网络节点的本地方案见 [本地 Ingress Addon](deploy/kustomize/addons/local-ingress/README.md)，实际检查结果见 [HTTPS 入口检查](docs/plan7/evidence/p7-local-https-entry-check.md)。

### 自定义部署与卸载

完整归档含 CLI、许可证和三个 Values 示例。解压后可按环境调整 `values/dockerhub-beta.yaml`，向 `validate` 和 `install` 传入相同的 `--values <文件>`。生产示例需要外部依赖、TLS、密钥及真实镜像摘要，详见[部署手册](deploy/README.md)。

普通卸载保留 Namespace、PVC 和外部资源。确认所选集群和配置后执行 `agentxctl uninstall --target all`。数据清理条件见[卸载说明](deploy/README.md#卸载)。

## 已发布镜像

全部 11 个镜像均为 Linux AMD64。可用 [release-images.json](https://github.com/Minecodex/Agentx/releases/download/agentxctl-v0.0.6-beta/release-images.json) 核对各镜像的平台清单摘要和源码提交。

| 镜像 | 用途 |
|---|---|
| `kakj/agentx-web-console:v0.0.6-beta` | Web 管理控制台 |
| `kakj/agentx-platform-control:v0.0.6-beta` | Control API、发布和投影 |
| `kakj/agentx-runtime-gateway:v0.0.6-beta` | 应用调用和 Runtime 查询入口 |
| `kakj/agentx-workflow-runtime:v0.0.6-beta` | 调度、恢复和后台角色 |
| `kakj/agentx-workflow-worker:v0.0.6-beta` | 节点与 Agent 执行 |
| `kakj/agentx-sandbox-manager:v0.0.6-beta` | OpenSandbox 生命周期适配 |
| `kakj/agentx-egress-gateway:v0.0.6-beta` | 受控公网出口 |
| `kakj/agentx-observability:v0.0.6-beta` | Trace 摄取和查询 |
| `kakj/agentx-migrate:v0.0.6-beta` | MySQL/ClickHouse Migration |
| `kakj/agentx-bootstrap:v0.0.6-beta` | 幂等初始化检查 |
| `kakj/agentx-doctor:v0.0.6-beta` | 部署后依赖与权限检查 |

## 本地开发与测试

### 环境要求

- Rust 工具链由 `rust-toolchain.toml` 固定（当前为 1.97.1，Edition 2024）
- Node.js 24、pnpm 11.9.0
- Python 3.12 和 uv
- Helm 3 和 kubectl
- Docker
- Kubernetes 集群（用于集成测试）

### 开发流程

```bash
# 获取源码
git clone https://github.com/Minecodex/Agentx.git
cd Agentx

# 启用 corepack 并安装依赖
corepack enable
pnpm install --frozen-lockfile

# Python 依赖和代码检查
uv sync --frozen --group test
uv run --frozen --group test ruff check .
uv run --frozen --group test pytest tests/acceptance

# Rust 测试
cargo test --workspace

# 前端测试和构建
pnpm --filter @agentx/web test
pnpm build:web
```

### 统一门禁

```bash
cargo xtask check
```

快速检查（跳过 Clippy 和完整测试）：

```bash
cargo xtask check --fast
```

### 本地镜像构建

本地构建并导入 Kubernetes 镜像：

```bash
cargo xtask images --values deploy/values/local.yaml
```

仅构建特定服务：

```bash
cargo xtask images --values deploy/values/local.yaml --service platform-control --service web-console
```

### E2E 测试

Kubernetes 系统测试由 pytest 编排，创建临时 Namespace，浏览器场景由 Playwright 执行。普通 PR 运行源码和前端检查。完整托管验收另行运行 Minikube 系统测试与画布性能测试。开发 Beta 的制品核验和独立环境认证分别记录，详见 [CI 说明](docs/ci.md)。

```bash
# 基础设施测试
uv run --frozen --group test pytest tests/e2e --values deploy/values/local.yaml -m infrastructure

# 产品功能测试
uv run --frozen --group test pytest tests/e2e --values deploy/values/local.yaml -m product
```

## 文档

- [产品与架构索引](docs/README.md)
- [系统架构](docs/02-system-architecture.md)
- [Kubernetes 部署契约](docs/07-deployment.md)
- [部署与运维手册](deploy/README.md)
- [E2E 测试规范](docs/plan/e2e-testing-standard.md)
- [OpenSandbox 接入](deploy/opensandbox/README.md)
- [版本与画布管理](docs/plan8/09-version-canvases.md) · [中间消息与等待输入](docs/14-workflow-interactions.md)
- [外部知识检索](docs/plan8/11-knowledge-connections.md) · [用户记忆](docs/plan8/10-application-user-memory.md) · [应用评测](docs/plan8/12-application-evaluations.md)
- [业务网页、MCP 与工具审批](docs/plan9/README.md) · [批量调用](docs/plan10/README.md)
- [CPU Embedding 测试 Addon](deploy/kustomize/addons/cpu-embedding/README.md)
- [Docker Desktop 本地 Ingress](deploy/kustomize/addons/local-ingress/README.md)

## 贡献

欢迎贡献代码、报告问题或提出建议。开发时遵循 [AGENTS.md](AGENTS.md)，完成相关测试后向 `master` 提交 Pull Request；主分支受保护，需通过必选 CI 检查并解决审查意见后合并。验证命令见[本地开发与测试](#本地开发与测试)，合并规则见 [CI 说明](docs/ci.md)。ctl 发布包和镜像在合入主分支后按发布流程构建、校验和推送。

## 许可证

项目使用 [Apache License 2.0](LICENSE)。
