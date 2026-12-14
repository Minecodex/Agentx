# Agentx v0.0.6-beta

这个开发预发布版本提供 Windows x64 和 Linux x64 的 `agentxctl`、两份完整归档、对应的 SHA-256 校验文件，以及 11 个 Linux AMD64 镜像的摘要清单。CLI 内嵌四个 Helm Chart、Schema 和 `kakj/agentx-*:v0.0.6-beta` 配置。

## 主要变化

- 工作流支持 AI 编辑、版本画布与还原。节点可发送中间消息或等待补充输入。审批、工具调用和节点执行可以沿 Trace 追踪。
- 管理员可通过对话设计业务网页，预览和检查后交付给员工。应用也可发布为 MCP 工具并保留多个可用版本。
- 参数调用型应用支持从网页和 API 提交批次。每行独立执行，调用记录展示批次状态、失败项和单项结果。
- 应用可以把调用样本加入测试集，比较已发布工作流版本的评分。知识检索支持多个外部来源，长期记忆按应用用户区分。
- 更新桌面门户截图和安装文档，改善运行洞察图表文字对比度，修复切换 MCP 发布版本时的组件标识冲突。

## 安装和校验

先准备 Helm 3、kubectl、具有默认 StorageClass 的 Kubernetes 集群及可从 Runtime 访问的 OpenSandbox。按平台下载单文件和同名的 `.sha256` 并校验。Linux 需要 `chmod +x agentxctl-linux-x86_64`。执行 `validate` 检查配置，执行 `install` 安装，再运行 `status --output json` 和 `doctor`。

[安装命令与访问说明](https://github.com/Minecodex/Agentx/blob/agentxctl-v0.0.6-beta/README.md#快速部署-docker-hub-beta) · [部署手册](https://github.com/Minecodex/Agentx/blob/agentxctl-v0.0.6-beta/deploy/README.md) · [界面截图](https://github.com/Minecodex/Agentx/tree/agentxctl-v0.0.6-beta/docs/images)

旧版本数据和协议可能不兼容。建议在独立集群全新安装。已有部署请先备份并验证升级路径，自定义 Values 需要同步镜像标签。

## 验证范围

本次按开发 Beta 发布。制品核验覆盖常规 CI、两个平台的单文件和解压后运行、配置校验、Helm 渲染，以及 11 个公开镜像的平台、摘要和源码标签。随附的 `release-images.json` 标记为 `inspected`，没有镜像签名认证。

本次发布不以完整 Kubernetes 系统回归、画布性能、真实提供商质量、两小时容量、备份恢复、滚动升级或签名与 SPDX 认证为前提。此版本仅供开发和评估，未经生产认证。
