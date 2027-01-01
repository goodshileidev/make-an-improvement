# DOP-C02 概念答疑速查（按主题整理）

> 本页汇总常见混淆概念，按“身份与账户、日志监控与事件、容器与 Serverless、存储与备份、CI/CD 与制品、Patch/网络/EKS 默认配置”分组。每个问题给出一句话结论 + 考试判断点。

---

## 一、身份、账户与安全服务

### 1. Amazon Cognito 是什么？
面向**客户应用**的身份平台，分两部分：
- **User Pools（用户池）**：注册/登录、MFA、OIDC/OAuth2 token、社交/SAML 联合登录；API Gateway 可用 Cognito User Pool 做认证授权器。
- **Identity Pools（身份池）**：用已登录身份换取**临时 AWS 凭证**（STS）访问 AWS 资源。
> 区别：**IAM Identity Center** 是给企业内部员工/运维人员做跨 AWS 账户 SSO；**Cognito** 面向外部客户应用；Cognito 不是 AWS Organizations 账户，也不是 IAM 角色。

### 2. 什么是服务账户（service account）？
三种语境：
1. **共享服务/工具账户（shared services / tooling account）**：组织里放 CI/CD、制品库、共享网络的成员账户，通过 `sts:AssumeRole` 部署到应用账户；
2. **IAM 服务角色 / 服务关联角色**：如 CodeBuild service role、Lambda execution role、CloudFormation service role；不是 AWS 账户；
3. **Kubernetes ServiceAccount**：Pod 在集群里的身份，通过 IRSA（OIDC）或 EKS Pod Identity 映射到 IAM Role；不是 AWS 账户。

### 3. Delegated administrator 是什么？
Organizations **管理账户**把某个 AWS 服务的组织级日常管理**委派**给一个成员账户（例如安全工具账户）：
- 常见支持：GuardDuty、Security Hub、Firewall Manager、AWS Config、IAM Access Analyzer、IAM Identity Center、CloudFormation StackSets 等；
- 管理账户只负责**注册委派管理员**，日常运营在委派账户完成，便于分离职责与最小权限；
- 委派管理员不是“组织管理员”，只获得该服务的委派管理权限。

### 4. AWSSSOMemberAccountAdministrator vs AWSSSODirectoryAdministrator
IAM Identity Center 的两个 AWS 托管策略：
- **AWSSSODirectoryAdministrator**：管理 Identity Center 的**目录/用户/组**（directory 级管理）。
- **AWSSSOMemberAccountAdministrator**：在**成员账户**中管理 Identity Center 相关配置（如创建/分配 permission sets、成员账户授权），更符合“IAM 团队只管理成员账户权限集、不碰管理账户”的最小权限要求（Q270 选它，不选 DirectoryAdministrator）。

---

## 二、日志、监控与事件

### 5. CloudWatch Logs Subscription Filter vs Metric Filter
| 类型 | 作用 | 目的地/输出 |
|---|---|---|
| **Metric Filter（度量筛选器）** | 在日志事件中匹配模式，提取数值生成 **CloudWatch 自定义指标** | 指标 → Alarm/Dashboard；**不转发原始日志** |
| **Subscription Filter（订阅筛选器）** | 把匹配的**日志事件流**转发到下游处理 | Lambda / Kinesis Data Streams / Firehose / OpenSearch |

一句话：**Metric Filter 日志 → 指标；Subscription Filter 日志 → 下游消费者**。

### 6. CloudTrail 和 CloudWatch Logs 都“收日志”，区别是什么？
- **CloudTrail**：**AWS API 调用审计**——谁在何时、从哪里、对什么资源做了什么；管理事件默认记录，数据事件（S3 对象、Lambda 调用等）要手动开启且额外计费；可投递 S3/CloudWatch Logs，Event history 90 天。
- **CloudWatch Logs**：**运维日志与指标平台**——收应用/系统/Lambda/VPC 等日志，支持 Logs Insights、metric filter、subscription filter、alarm；不负责完整 API 审计。
> CloudTrail 可以把审计日志“送到”CloudWatch Logs，但两者解决的问题不同：**API 审计 vs 运行日志监控**。

### 7. CloudWatch Metric Streams 和 Logs Subscription Filter 什么区别？
- **Metric Streams**：把 **CloudWatch 指标**近实时流式发送到 Firehose/S3/第三方；按 namespace/metric 过滤，可自动包含新增指标。
- **Logs Subscription Filter**：把 **CloudWatch Logs 日志事件**实时转发到 Lambda/Kinesis/Firehose/OpenSearch。
> **指标 vs 日志**，不是替代关系；Q341 要“收集性能/自定义指标并转换后存 S3”选 Metric Stream + Firehose + Lambda。

### 8. CloudWatch Synthetics Canary 是什么？
- 按计划运行的**合成监控脚本**（Node.js/Python），模拟真实用户旅程、API 调用、页面加载；
- 输出可用性/延迟/截图/日志等，可配 CloudWatch alarm；
- 用于主动探活、部署后验证新版本（Q416 失败可触发 ECS 回滚）；
- 不是 ALB health check（只探单目标 HTTP/TCP），也不是 X-Ray 追踪。

### 9. Config Aggregator 是干什么的？
- AWS Config **多账户、多区域配置与合规数据的集中聚合视图**；
- 在聚合账户/区域中查看各来源账户的资源配置、合规结果、规则统计；
- 只读聚合，**不采集原始日志**（不是 CloudTrail/CloudWatch 日志汇聚），也**不执行修复**；修复仍由 Config remediation/SSM Automation 完成。
- 组织聚合器可由委派管理员管理。

### 10. EventBridge DLQ 是什么？
- 给 EventBridge 规则目标配置的**死信队列**：目标调用失败且重试耗尽后，把事件送入 SQS 队列，便于后续排查/重放；
- **只支持 SQS standard 队列**，不支持 FIFO；队列需允许 EventBridge 写入（队列策略）；
- 排查为什么规则没命中，可额外把 **CloudWatch Logs log group** 设为目标查看事件（Q237 两件套：SQS standard DLQ + Logs target）。

### 11. AWS Health 和 Trusted Advisor 区别？
- **AWS Health**：AWS **服务健康事件/账户事件与计划维护通知**（如 EC2 scheduled maintenance），可通过 EventBridge 接收（Q123）。
- **Trusted Advisor**：账户**最佳实践检查**（成本、性能、安全、容错、服务配额、运营卓越）；服务配额快满用它（Q182）；可用 Support API 刷新检查并通过 EventBridge 事件自动化。
- 两者都不是应用指标监控（CloudWatch）或威胁检测（GuardDuty）。

### 12. Device Farm 干什么的？
AWS Device Farm：在**真实移动设备/浏览器**上测试 Android/iOS/Web 应用的托管服务（自动化/手动测试、视频/日志/性能报告）。在 EventBridge 事件路由题里通常是干扰项（Q237）。

### 13. Lambda 的 15 分钟限制是怎么回事？
- Lambda 单次调用**最大执行时间 15 分钟（900 秒）**，默认超时 3 秒；
- 超过 15 分钟的批处理/长任务不能直接放 Lambda，改用 Step Functions 编排、ECS/Fargate、EC2、AWS Glue（Q471 的 10–30 分钟 Python 批处理选 Glue Python Shell）、AWS Batch 等。

---

## 三、容器、可观测性与 Serverless

### 14. CloudWatch Agent 的 StatefulSet / Sidecar 是做什么的？
- **StatefulSet**：Kubernetes 给**有状态应用**用的控制器（稳定的 Pod 名、顺序、持久卷）；**不是**节点级监控代理的正确形态。题中把 CloudWatch agent 部署为 StatefulSet 是干扰项（Q298）。
- **Sidecar**：与业务容器在同一个 Pod 内运行的旁路容器：
  - **CloudWatch agent sidecar**：抓取应用本地端口指标（如 JVM 9404）和日志 → CloudWatch（Q282）；
  - **ADOT sidecar**：在同 Pod 内接收/采集 OpenTelemetry 指标、追踪、日志 → CloudWatch/X-Ray/Managed Prometheus。
- 节点级采集（每个节点一份）通常用 **DaemonSet**；Fargate 场景用 sidecar/受支持的 collector 方式。

### 15. ADOT Collector DaemonSet、IRSA 分别干什么？
- **ADOT Collector**（AWS Distro for OpenTelemetry）：采集/处理 OpenTelemetry 指标、追踪、日志并发送到 CloudWatch、X-Ray、Managed Prometheus 等；部署为 **DaemonSet** 时在每个节点运行一份，负责节点/Pod 级遥测。
- **IRSA（IAM Roles for Service Accounts）**：把 Kubernetes **ServiceAccount** 映射到 **IAM Role**：EKS 配置 **OIDC provider**，IAM role 的 trust policy 用 `:sub` 条件限定命名空间/ServiceAccount；Pod 用 WebIdentity token 换临时 AWS 凭证。Q298 的 IRSA 方案需要 OIDC provider + 最小权限 `CloudWatchAgentServerPolicy`。
- 对比 **Pod Identity**：不需要每集群 OIDC provider，但需要 EKS Pod Identity Agent add-on + EKS Auth API 可达。

### 16. CloudWatch Agent Sidecar / ADOT Sidecar 什么场景用？
应用跑在 ECS/EKS/Fargate、需要从**同一个 Pod/任务内部**采集应用指标或日志，又不想在每个节点装 agent 时用 sidecar。典型：Q282 的 Fargate JVM 指标从 9404 端口采集，用 CloudWatch agent sidecar 或 ADOT sidecar + target tracking/step scaling。

### 17. HPA vs VPA（Vertical Pod Autoscaler）
- **HPA（Horizontal Pod Autoscaler）**：调**Pod 副本数**（横向扩缩），依据 CPU/内存/自定义指标。
- **VPA（Vertical Pod Autoscaler）**：调 **Pod 的 CPU/内存 requests/limits**（纵向扩缩），必要时重建 Pod；适合 requests 设置不合理导致 HPA 误判的场景（Q162 新应用部署即扩到最大 Pod 无流量 → VPA）。
- **Cluster Autoscaler**：调**节点数**（节点容量不够时加节点）；三者层次不同。

### 18. SQS 的两种队列：Standard vs FIFO
| 特性 | Standard | FIFO |
|---|---|---|
| 投递语义 | 至少一次（可能重复） | 恰好一次（去重） |
| 顺序 | 尽力而为，不保证顺序 | 按 Message Group ID 严格有序 |
| 吞吐 | 近乎无限 | 低于 Standard（可通过批处理提升） |
| 去重 | 无内置去重 | 5 分钟去重间隔（DeduplicationId / content-based） |
| 典型用途 | 高吞吐解耦、可接受重复/乱序 | 订单/金融等必须顺序与去重的场景 |

> EventBridge DLQ 只支持 **Standard**，不支持 FIFO（Q237 的坑）。

### 19. Kinesis Enhanced Fan-Out、ParallelizationFactor、ReportBatchItemFailures
- **Enhanced Fan-Out（EFO）**：给每个注册消费者**专用 2 MiB/s 每分片吞吐**（SubscribeToShard 推送），延迟更低；共享模式是多个消费者共享每分片 2 MiB/s 轮询。
- **ParallelizationFactor**：Lambda Kinesis event source mapping 参数，允许每个分片同时处理多个批次（最多 10），提高并发/降低积压延迟（Q217）。
- **ReportBatchItemFailures**：Lambda 可返回失败消息 ID/序列号列表，只重试失败项，避免整批重试导致重复；用于 SQS、Kinesis、DynamoDB Streams 等 event source mapping（Q168）。

### 20. awsfirelens 是什么？
- ECS 任务的 **FireLens 日志驱动**：用 Fluent Bit/Fluentd 作为日志路由 sidecar/容器，把任务日志转发到 CloudWatch Logs、S3、Firehose、OpenSearch 或第三方；
- `awsfirelens` 是任务定义里的 `logDriver`，需配 Fluent Bit 配置（来源、匹配、目标）。
- 对比 `awslogs`：直接发 CloudWatch Logs；Q478 选 `awslogs` → CloudWatch Logs subscription filter → Firehose → S3 的组合（不是 awsfirelens）。

---

## 四、存储、备份与数据保护

### 21. AWS Backup 是什么？
- 托管**集中备份服务**：用备份计划/规则按标签/资源纳管 EBS、EC2、RDS、Aurora、DynamoDB、EFS、S3、FSx 等；
- 恢复点存放在 **Backup Vault**，支持跨区域/跨账户复制、生命周期、审计；
- **Vault Lock**（Governance/Compliance 模式）防删除/防改保留期；
- 支持 Restore Testing 定期验证恢复；
- 跨账户复制需目标账户 vault access policy 允许源账户 + KMS key policy 授权（Q271），不是 S3 复制替代品。

### 22. FSx for NetApp ONTAP 的技术和业务目的？
- **技术**：AWS 托管的 NetApp ONTAP 文件系统，支持 **SMB（Windows）+ NFS（Linux）+ iSCSI** 多协议；提供 Snapshot、SnapMirror 跨区域复制、FlexClone、去重/压缩、加密等企业 NAS 功能。
- **业务目的**：把依赖 NetApp 功能/多协议共享存储的本地 Windows/Linux 应用**低改造迁移上云**；用 **SnapMirror** 做跨区域 DR 复制（Q266 需要 SMB+NFS 共享存储 + pilot light 灾备 → FSx for ONTAP）。

### 23. S3 Batch Operations 能做什么？有对应 single operations 吗？
- **批量操作**：基于 manifest 对海量对象执行：复制（Copy）、批量复制（Batch Replication）、恢复归档、修改 Storage Class、加标签/ACL、Object Lock 保留/法律保留、**调用 Lambda** 执行自定义操作等；需要 IAM role + 完成报告。
- **没有单独的“single operations”来批量执行**；单个对象操作就是普通 S3 API/控制台（PutObject/CopyObject/DeleteObject/PutObjectTagging/RestoreObject 等）。Batch Operations 是为“按清单对大量对象批量、可追踪、可重试”设计（Q219/Q213/Q479）。
- 存量对象复制、失败复制重试、批量删除重复（通过 Lambda）都用它。

### 24. S3 流水线“通用制品”是什么？制品桶策略是什么？
- **通用制品（artifact）**：CodePipeline/CodeBuild 在阶段间传递的文件/压缩包，例如源码 zip、构建输出 jar/war、测试报告、CloudFormation 模板、Lambda 部署包、`imagedefinitions.json` 等；放在 S3 artifact bucket。区别于 **CodeArtifact 的包依赖**和 **ECR 的容器镜像**。
- **制品桶策略**：S3 bucket policy，允许流水线服务角色/跨账户目标角色读/写制品；跨账户还必须配 **customer managed KMS key policy** 允许解密（Q121）。

---

## 五、CI/CD、制品仓库与容器镜像

### 25. CodePipeline 的 QUEUED / PARALLEL / SUPERSEDED 三种执行模式
| 模式 | 行为 | 适用场景 |
|---|---|---|
| **QUEUED** | 当前执行结束后再顺序执行新请求，排队不丢失 | 主分支生产发布，必须等前一次测试/部署完成（Q410） |
| **PARALLEL** | 多个执行同时运行 | PR 验证，希望快速反馈（Q410） |
| **SUPERSEDED** | 新执行开始时，取消（supersede）正在运行的旧执行 | 快速迭代只关心最新一次构建/PR 结果；不适合必须完成的发布 |

### 26. CodeArtifact 的 Domain 是什么？
- CodeArtifact 的**顶层管理容器**：多个 repositories 属于同一个 domain，共享 KMS 密钥、域名/资源策略和包空间规则；
- 可跨账户共享 domain/repository（domain policy 或 repository policy）；
- Q262：在共享服务账户建 **domain**，各团队在自己账户建 repository，共享仓做 upstream；
- 对下游：domain 是组织内包管理的治理边界。

### 27. Repository policy + Package origin controls 是什么？
- **Repository policy**：CodeArtifact 仓库的资源策略，控制**跨账户**谁可以读/发布该仓库的包。
- **Package origin controls**：控制包**从哪里进入仓库**的三个开关（ALLOW/BLOCK）：
  - `PUBLISH`：是否允许直接发布新包；
  - `EXTERNAL_UPSTREAM`：是否允许从公共外部仓库引入；
  - `INTERNAL_UPSTREAM`：是否允许从内部上游仓库引入。
- 目的：防依赖混淆/供应链污染；Q468 要求只从本地 on-prem 仓库获得包 → `EXTERNAL_UPSTREAM=BLOCK`、`INTERNAL_UPSTREAM=ALLOW`、`PUBLISH=ALLOW`。

### 28. ECR enhanced scanning vs basic scanning
| | Basic scanning | Enhanced scanning |
|---|---|---|
| 引擎 | ECR 基础扫描 | Amazon Inspector |
| 触发 | 推送镜像时扫描 | 推送时 + 持续/定期重新扫描 |
| 范围 | OS 软件包（基础 CVE） | OS + 编程语言包/依赖，漏洞信息更丰富 |
| 场景 | 简单按推送扫描 | 要求定期持续扫描、详细漏洞报告（Q312） |

### 29. Patch Manager 的 BaselineOverride 是什么意思？
- Patch baseline 规定“批准/拒绝哪些补丁、按 OS 分类”。
- `AWS-RunPatchBaseline` 文档支持 `BaselineOverride` 参数：执行补丁扫描/安装时，**临时用一个自定义 patch baseline 覆盖默认基线**。
- Q333：自定义基线可以同时包含**默认 OS 仓库 + 公司自定义仓库**；运行时用 `BaselineOverride` 指定它，不必维护两个基线来回切换。

---

## 六、EKS 默认配置与其他常见 AWS 默认值

### 30. EKS 的 172.17.0.0/16 是什么？还有类似默认配置吗？
- Q396 的 **`172.17.0.0/16`** 是 EKS 节点上 Docker/CNI 本地网络默认网段；**VPC 子网不能与它重叠**，否则节点加入集群失败（NodeCreationFailure）。
- 另一个常考默认值：EKS **Kubernetes Service ClusterIP 网段**，如果创建集群时未指定 `serviceIpv4Cidr`，AWS 会分配 **`10.100.0.0/16` 或 `172.20.0.0/16`** 之一（创建后不可改，且不能与 VPC/连接网络重叠）。
- EKS 的 Pod 使用 **VPC CNI** 时直接从 VPC 子网分配 IP，**没有固定的 Pod CIDR**；安全组/子网 IP 数量会限制可调度 Pod 数。
- 其他常考默认值：
  - EKS 控制面日志（API/audit/authenticator/controllerManager/scheduler）默认**关闭**，需手动开启；
  - EKS API endpoint 默认**公网可访问**，需配置私有访问/限制 CIDR；
  - EKS Pod Identity Agent 需**额外安装 add-on**；IRSA 需创建 OIDC provider；
  - CoreDNS、kube-proxy、VPC CNI 默认作为 add-on 安装；EBS CSI driver 在新版集群通常需自行安装；
  - S3 新桶：默认阻止公共访问、SSE-S3 默认加密、Bucket owner enforced（ACL 禁用），版本控制默认关闭；
  - EC2：basic monitoring 默认 5 分钟（detailed 1 分钟需开），默认安全组默认仅允许同组自访问，终止保护默认关闭；
  - CloudTrail：管理事件默认记录、数据事件默认不开且额外计费，Event history 90 天，日志完整性校验默认关闭；
  - CloudWatch Logs 默认永不过期；SQS 默认 visibility timeout 30 秒、消息保留默认 4 天（最大 14 天）；
  - Lambda 默认超时 3 秒（最大 15 分钟）、默认内存 128 MB；异步调用默认重试 2 次；
  - Organizations 默认给 root 附 `FullAWSAccess` SCP；新账户自动有 `OrganizationAccountAccessRole`；
  - ECR 默认关闭推送时扫描；CodePipeline/Config/GuardDuty/Security Hub 等需要显式启用；Config recorder 默认未开启。
- 记忆方法：**“默认关闭/需手动开启”**的多是：CloudTrail data events、EKS control plane logging、EKS private endpoint、EBS CSI、ECR scan on push、Config recorder、VPC Flow Logs、detailed monitoring。**“默认自带”**的多是：S3 BPA/SSE-S3、Organizations FullAWSAccess、新账户 OrganizationAccountAccessRole、VPC CNI/kube-proxy/CoreDNS。

---

## 七、术语补充与缩写解释（针对 StatefulSet / ADOT / IRSA / ONTAP / KMS / CNI 等）

### 31. StatefulSet、DaemonSet、Deployment、Sidecar 到底什么区别？
Kubernetes 里“谁负责管 Pod”的不同控制器/模式：

| 名称 | 作用 | 类比 | 典型用途 |
|---|---|---|---|
| **Deployment** | 管理无状态 Pod 的副本数、滚动更新 | 一排可互换的客服 | Web 前端、无状态 API |
| **StatefulSet** | 给**有状态应用**管理 Pod：稳定的 Pod 名称（如 `db-0`、`db-1`）、固定顺序启停、每个 Pod 独立持久卷（PVC） | 有编号、有固定储物柜的座位 | 数据库、Kafka、ZooKeeper、Elasticsearch |
| **DaemonSet** | 保证**每个节点（worker node）上运行一份 Pod** | 每台服务器装一个监控探头 | 节点级监控 agent、日志收集器、CNI、kube-proxy |
| **Sidecar（边车）** | 和业务容器放在**同一个 Pod** 里一起运行的辅助容器；共享网络（localhost）和卷 | 每个业务员配一个随身助手 | 应用指标采集、日志转发、Envoy/ADOT/CloudWatch agent sidecar |

- **“节点”是什么**：EKS 集群里的 **worker node**，即运行 Pod 的 EC2 实例（或受支持的节点环境）。DaemonSet 的“每个节点一个”指每台 EC2 worker node 上跑一个 agent Pod，用来采集该节点上的所有 Pod/主机指标；不是每个业务 Pod 一个。
- **为什么监控 agent 不用 StatefulSet**：监控 agent 不需要 `agent-0/agent-1` 的稳定身份和独立持久卷，而是希望**每个节点都覆盖**；用 StatefulSet 不能保证每节点覆盖，也不适合。Q298 的 A 选项错误。
- **Sidecar 什么时候用**：想让采集器和业务 Pod **同生共死、按业务副本数扩缩**，并从应用本地端口抓指标时用 sidecar（Q282 的 CloudWatch agent sidecar / ADOT sidecar）。

### 32. ADOT 是什么的缩写？
- **ADOT = AWS Distro for OpenTelemetry**，AWS 支持的 OpenTelemetry 发行版。
- **OpenTelemetry（OTel）** 是开源可观测性标准/框架，统一采集 **Metrics（指标）、Traces（追踪）、Logs（日志）**。
- **ADOT Collector** 是 OpenTelemetry Collector 的 AWS 发行版：接收/抓取遥测数据，处理（过滤/批处理）后发到 CloudWatch、X-Ray、Amazon Managed Prometheus、S3 等。
- **ADOT sidecar**：Collector 作为 business Pod 的 sidecar 运行，只服务这个 Pod；**ADOT Collector DaemonSet**：Collector 部署为 DaemonSet，**每个节点一份**，服务该节点上所有 Pod/主机指标。

### 33. IRSA、HPA、VPA 分别是什么缩写？
| 缩写 | 英文全称 | 中文 | 作用 |
|---|---|---|---|
| **IRSA** | **IAM Roles for Service Accounts** | 服务账户的 IAM 角色 | 把 Kubernetes **ServiceAccount** 绑定到 IAM Role：EKS 用 OIDC provider + trust policy（`:sub` 限定命名空间/ServiceAccount），Pod 用 WebIdentity token 换取临时 AWS 凭证 |
| **HPA** | **Horizontal Pod Autoscaler** | 水平 Pod 自动扩缩容 | 根据 CPU/内存/自定义指标调整 **Pod 副本数** |
| **VPA** | **Vertical Pod Autoscaler** | 垂直 Pod 自动扩缩容 | 根据历史/实时用量调整 Pod 的 **CPU/memory requests/limits**（可能重启 Pod） |

补充：
- 与 IRSA 对比的是 **EKS Pod Identity**：用 Pod Identity Agent + EKS Auth API 发凭证，不需要每集群 OIDC provider。
- 与 HPA/VPA 对比的是 **Cluster Autoscaler**：调整 **节点数量**（节点容量不够时扩容节点）。

### 34. awsfirelens 的 Fluent Bit / Fluentd 是什么？awsfirelens 是 log driver 吗？
- **Fluentd**（Ruby 编写）和 **Fluent Bit**（C 编写、轻量）都是开源**日志收集/转发器**：从输入采集日志，做解析/过滤/格式化后发到多个目的地（CloudWatch Logs、S3、Firehose、OpenSearch、第三方）。
- **awsfirelens 是 ECS/Fargate 任务定义里的一个 log driver 名称**（`logDriver: "awsfirelens"`）：
  - 它让 ECS 把容器日志交给同任务里的 **FireLens 日志路由器容器**（Fluent Bit 或 Fluentd）；
  - 该路由器再根据配置（`firelensConfiguration` + Fluent Bit 配置）把日志发到 CloudWatch Logs/S3/Firehose/OpenSearch 等；
  - **awsfirelens 不是 Fluent Bit 本身**，它是 ECS 与 FireLens 路由容器之间的日志驱动接口。
- 对比 `awslogs` driver：直接把日志发到 CloudWatch Logs。

### 35. NetApp ONTAP 是 NetBIOS 协议吗？ONTAP 是什么缩写？NetApp 是什么？
- **NetApp**：一家企业级存储厂商（NetApp, Inc.）的公司名。
- **ONTAP**：NetApp 的**存储操作系统/数据管理软件**（早期叫 Data ONTAP）。历史缩写是 **Open Network Technology for Appliance Products**（现代 NetApp 通常直接把它当产品名使用，不再强调缩写）。
- 它支持多种协议：**SMB/CIFS（Windows 文件共享）**、**NFS（Linux 文件共享）**、iSCSI、FC/NVMe 等；还提供 Snapshot、SnapMirror 复制、FlexClone、去重压缩等。
- **不是 NetBIOS**：NetBIOS 是早期 Windows 局域网名称/会话协议，常与 SMB 一起出现；ONTAP 是存储操作系统，和 NetBIOS 不是一回事。
- **AWS 上的产品**：**Amazon FSx for NetApp ONTAP**，把 ONTAP 能力托管到 AWS，适合需要 SMB+NFS 多协议共享存储、SnapMirror 跨区 DR 的企业应用（Q266）。

### 36. 为什么跨账户要用 customer managed KMS key policy？不能用 AWS managed key 或 S3 managed key 吗？
分三种加密方式：

| 加密方式 | 密钥谁管理 | 跨账户控制的限制 |
|---|---|---|
| **SSE-S3**（S3 managed key） | S3 内部托管（AES-256），没有 KMS key policy | 无法通过 KMS key policy 做跨账户授权；跨账户访问只能靠 S3 bucket policy，且无法自定义 KMS 权限/审计/轮换 |
| **SSE-KMS + AWS managed key**（如 `aws/s3`） | AWS 管理密钥策略；**不能修改 key policy**，不能跨账户共享 | 跨账户角色拿不到 `kms:Decrypt` 授权；无法满足跨账户制品加密/解密 |
| **SSE-KMS + customer managed key（CMK）** | 客户管理 key policy、权限、轮换 | 可以在 key policy 中允许**目标账户角色**执行 `kms:Decrypt`，配合 bucket policy 实现跨账户读取（Q121） |

所以：
- **S3 managed key / SSE-S3** 没有可编辑的 KMS key policy，不能按“跨账户角色”精细授权；
- **AWS managed KMS key**（`aws/s3`、`aws/ebs` 等）的 key policy 由 AWS 管理、不能改，也不能跨账户共享；
- 需要**跨账户加密/解密**（如 CodePipeline 制品、跨账户 S3/KMS、EBS/RDS）时必须创建 **customer managed KMS key**，在 key policy 里显式授权目标账户/角色 `kms:Decrypt`/`kms:GenerateDataKey`，同时调用方 IAM 策略也要允许这些 KMS 动作；S3 侧还要 bucket policy 允许 S3 读取。

### 37. OS 包基础 CVE、OS 仓库是什么？
- **CVE = Common Vulnerabilities and Exposures**：公开的漏洞编号（如 `CVE-2024-xxxxx`），记录已公开的安全漏洞。
- **OS 包（OS package）**：操作系统发行版提供的软件包，如 Amazon Linux 的 RPM 包、Ubuntu 的 deb 包（openssl、glibc、kernel 等）。
- **基础 CVE 扫描（basic scanning）**：按已安装 OS 包的版本匹配已知 CVE 漏洞库，检查操作系统层的已知漏洞；ECR Basic scanning 主要针对 OS 包，推送时扫描一次。
- **OS 仓库（OS repository）**：操作系统软件包源/仓库（如 Amazon Linux 的 yum repo、Ubuntu apt repo、RHEL Satellite repo）。
  - Patch Manager 的 **Patch Baseline** 从配置的 OS 仓库中选择/批准补丁；
  - 企业也可以有自己的**自定义补丁仓库**（内部应用补丁），并与默认 OS 仓库一起放进一个自定义 baseline（Q333）；
  - `BaselineOverride` 是运行时指定使用哪份自定义基线。

### 38. VPC CNI 的 CNI 是什么？
- **CNI = Container Network Interface**：Kubernetes/CNCF 定义的容器网络插件接口标准。
- **Amazon VPC CNI plugin**：EKS 默认网络插件，为每个 Pod 从 VPC 子网分配一个**真实 VPC IP**（通过 ENI 辅助 IP），使 Pod 像 VPC 内资源一样直接使用 VPC 路由、安全组、VPC 流日志。
- 因此：
  - Pod IP 来自 VPC 子网，子网 IP 数量/实例 ENI 与 IP 限额会影响**节点可运行 Pod 数**；
  - 节点需要能访问 EC2 API 来给 ENI 分配 IP（节点 IAM role 权限）；
  - 这也是为什么“VPC 子网与节点本地 `172.17.0.0/16` 重叠”会导致 EKS 节点加入异常（Q396）。

### 39. Pod Identity Agent add-on、EBS CSI add-on、Config Recorder 是什么？
- **EKS Pod Identity Agent add-on**：运行在 EKS 节点上的 DaemonSet/附加组件，提供本地凭证端点；Pod 的 SDK 向它请求凭证，Agent 通过 **EKS Auth API** 使用 Pod Identity association 换取 IAM Role 临时凭证。使用 Pod Identity 必须安装它，且节点能访问 EKS Auth API。
- **EBS CSI add-on（Amazon EBS CSI driver）**：EKS 的 CSI 存储驱动附加组件（Container Storage Interface，容器存储接口），负责动态创建/挂载/卸载 EBS 卷，让 PVC/PV 能使用 EBS；没有它，EBS 卷不能作为 Kubernetes 持久卷正常使用。
- **AWS Config Recorder（配置记录器）**：AWS Config 的核心组件，负责监控账户中支持资源类型的配置变化、收集配置项和关系、形成配置历史；**默认未开启**，需要按账户/区域启用并指定 IAM role。

### 40. SQS 的 visibility timeout 是什么意思？
- 消费者从 SQS 收到消息后，消息进入 **in-flight** 状态，在 **visibility timeout（可见性超时）** 期间**其他消费者看不到这条消息**，防止重复处理；
- 默认 30 秒，最大 12 小时；
- 如果消费者在超时前没删除消息（处理失败/崩溃/太慢），超时后消息重新变为可见，可能被重新投递；
- 处理完成后要 `DeleteMessage`；处理时间长的任务需要延长 visibility timeout 或使用 `ChangeMessageVisibility` 心跳续期；
- 注意：**不是**消息保留期（message retention period，默认 4 天，最大 14 天）。

### 41. EC2 basic monitoring 5 分钟 / detailed monitoring 1 分钟是数据频度吗？
- **是的**，指 CloudWatch 接收 EC2 **内置指标**的采样/发布间隔（数据粒度）：
  - **Basic monitoring**：免费，默认 **5 分钟**一个数据点；
  - **Detailed monitoring**：付费开启，**1 分钟**一个数据点，告警响应更快。
- 注意：
  - 这不包括内存、磁盘使用率等 OS 级指标，那些需要安装 **CloudWatch agent** 采集自定义指标；
  - 自定义指标可以用 `PutMetricData` 按秒级/分钟级发送；
  - 与 EC2 状态检查（status check）和 CloudWatch alarm 的 `Period` 是两个概念：采集频度是原始数据点间隔，alarm 的 Period 是统计窗口。

---

*来源参考：[NetApp ONTAP 概念](https://docs.netapp.com/us-en/ontap/pdfs/sidebar/Learn_about_ONTAP.pdf)、[EKS Kubernetes Network Config](https://docs.aws.amazon.com/eks/latest/APIReference/API_KubernetesNetworkConfigResponse.html)、[IAM 策略求值](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html)。*

---

## 八、三个细节补充：OIDC `:sub`、HPA 为什么会扩到最大、FireLens 路由容器

### 42. IRSA trust policy 里的 `:sub` 是什么缩写？
- `:sub` 是 OIDC / JWT token 里的 **subject（主体标识）** 声明（claim），不是 subscribe 或 subtract。
- 一个 OIDC token 常见声明：
  - `iss` = issuer（签发者，EKS 集群 OIDC provider URL）
  - `aud` = audience（受众，IRSA 里是 `sts.amazonaws.com`）
  - **`sub` = subject**：这个 token 代表的身份标识。IRSA 投影的 Kubernetes ServiceAccount token 中，`sub` 的值形如：
    `system:serviceaccount:<namespace>:<service-account-name>`
- Trust policy 中条件：
  ```json
  "Condition": {
    "StringEquals": {
      "oidc.eks.<region>.amazonaws.com/id/<cluster-id>:sub":
        "system:serviceaccount:default:my-sa",
      "oidc.eks.<region>.amazonaws.com/id/<cluster-id>:aud":
        "sts.amazonaws.com"
    }
  }
  ```
  作用：只有这个命名空间/这个 ServiceAccount 签发的 token 才能 AssumeRole 到该 IAM Role，避免集群里其他 ServiceAccount 冒用该角色。

### 43. 为什么 `requests` 设置过低会导致 HPA 一部署就扩到最大？
HPA 计算副本数的核心公式（以 CPU 利用率为例）：

```text
期望副本数 = ceil(当前副本数 × 当前指标值 / 期望指标值)
CPU 利用率 = 实际 CPU 使用量 / Pod 的 CPU requests
```

HPA 默认目标通常是“平均 CPU 利用率 80%”，注意**分母是 Pod 的 CPU requests，不是 limits，也不是节点总 CPU**。

- 假设 Pod 的 `requests.cpu = 10m`（0.01 核），但应用启动时实际用 CPU 50m：
  - 利用率 = 50m / 10m = **500%**；
  - 目标 80%；
  - 期望副本数 = ceil(当前副本数 × 500% / 80%) ≈ 当前 × 6.25；
  - 连续计算后很快撞到 `maxReplicas`，**看起来一部署就扩到最大**。
- 即使没有用户流量，应用启动/JVM预热/初始化也可能消耗一些 CPU；requests 太低会把这种正常消耗放大成几百个百分点利用率。
- **VPA** 的作用是根据历史/实时用量调整 requests/limits，使 requests 更贴近真实需求；正确设置 requests 后，HPA 的利用率才有意义，不会因分母过小误扩。

### 44. FireLens 路由容器是什么？
- 在 ECS/Fargate 任务定义里，除了业务容器，再添加一个 **FireLens 容器**（通常用 AWS for Fluent Bit 镜像，或 Fluentd 镜像），并给它配置 `firelensConfiguration`。
- 业务容器的日志驱动设为 `awsfirelens`，ECS 会把业务容器的 stdout/stderr 交给这个同任务内的 FireLens 容器。
- FireLens 容器负责：解析日志、过滤、批量缓冲，再路由到 CloudWatch Logs、S3、Firehose、OpenSearch、第三方日志平台；因此称为 **日志路由器（log router）**。
- 它和业务容器运行在同一个 ECS 任务里（共享网络/卷），需要由 task IAM role 具备目标日志服务的写入权限；与 `awslogs` 直接写 CloudWatch Logs 相比，它支持更灵活的多目的地/自定义解析。

---

*来源：[EKS IRSA / OIDC 文档](https://docs.aws.amazon.com/eks/latest/userguide/iam-roles-for-service-accounts.html)、[Kubernetes HPA 算法](https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/)、[AWS FireLens](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/using_firelens.html)。*

---

## 九、补充：投影 Token 与 Kubernetes requests / limits

### 45. “投影 token”是什么？为什么叫“投影”？英文是什么？
- 英文常写 **projected token**，完整叫 **projected service account token**（也写作 bound service account token / projected volume token）。
- Kubernetes 的 **Projected Volume（投射卷）** 可以把多个来源（ConfigMap、Secret、Downward API、ServiceAccountToken）**动态投射（挂载）**到 Pod 的文件系统里。
- IRSA 使用的就是 **ServiceAccountTokenProjection**：
  - kubelet 通过 Kubernetes TokenRequest API 为 Pod 申请一个 **短期、指定受众（audience）** 的 JWT token；
  - 这个 token 被写入 Pod 内的文件（例如 `/var/run/secrets/eks.amazonaws.com/serviceaccount/token`，或默认 ServiceAccount token 路径），而不是长期存放在 Secret 里；
  - token 有过期时间，kubelet 会自动续期/刷新。
- **为什么叫“投影”**：它不是 Pod 自己生成的静态文件，而是 Kubernetes 控制面/kubelet 把“外部身份令牌”以**动态挂载视图**的形式投射进 Pod，像把外部数据投影到 Pod 的卷里。类似投影卷也能把 ConfigMap/Secret 的当前内容投射成文件。
- IRSA 流程：Pod 启动 → 读取投影 token 文件 → 调 `sts:AssumeRoleWithWebIdentity`（带 token 和 role ARN）→ STS 校验 OIDC issuer、`aud`、`sub` → 返回临时 AWS 凭证。这里 token 的 `sub` 就是 `system:serviceaccount:<namespace>:<sa>`。

### 46. requests / limits 分别代表什么业务或技术指标？
它们不是业务 KPI（如 QPS、延迟），而是 Kubernetes 的**容器资源声明参数**（CPU、内存等）：

| 参数 | 含义 | 技术作用 | 设置依据 |
|---|---|---|---|
| **requests** | 容器**申请/保证**的资源量（调度预留） | 调度器按节点可分配资源决定 Pod 放哪台节点；CPU request 是 CPU 份额/HPA 利用率的分母；内存 request 影响调度和 QoS | 按应用**稳态/正常**资源需求设（如平均 CPU、工作集内存）；不是峰值 |
| **limits** | 容器**最多可以使用**的上限 | 硬上限：CPU 超限被节流（throttle）；内存超限会被 OOMKilled | 按可接受峰值 + 余量设，或 requests=limits 获得 Guaranteed QoS |

- **CPU**：`requests.cpu: 200m` = 0.2 vCPU，`limits.cpu: 1` = 最多 1 vCPU；HPA 的 CPU 利用率 = 实际使用 / requests，所以 requests 过低会让 HPA 利用率被放大（见第 43 节），requests 过高则浪费调度容量。
- **内存**：`requests.memory: 256Mi` 是调度预留，`limits.memory: 512Mi` 是 OOM 硬上限；内存不是可压缩资源，超 limits 会直接杀容器。
- **怎么定**：看监控中的 CPU 使用率、内存 working set（CloudWatch Container Insights、Prometheus、Metrics Server）或让 **VPA** 给出推荐值；再结合压测/峰值设置 limits。requests/limits 属于容量规划参数，间接影响成本、稳定性和延迟，但不是业务指标本身。
