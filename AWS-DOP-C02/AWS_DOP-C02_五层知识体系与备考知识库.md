# AWS DOP-C02 五层知识体系与备考知识库

> 由 `AWS_DOP-C02_五层知识体系与备考知识库.xlsx` 自动生成；包含全部 16 个有机整合后的工作表（历史快照已归档，不再混入当前表）。

## 工作表目录
1. 00_学习导航
2. 01_SDLC自动化
3. 02_配置管理与IaC
4. 03_弹性云方案
5. 04_监控与日志
6. 05_事件响应
7. 06_安全与合规
8. 07_服务对比
9. 08_基础概念
10. 09_考试重点
11. 10_范围与资料
12. 11_易混服务对比
13. 12_AWS设计背景与文档索引
14. 13_新考点专项题
15. 14_2027-01-01完成总览
16. 15_全部477题状态与错题核查

## 00_学习导航

| AWS DOP-C02 知识体系与备考知识库 |  |  |  |  |  |
|---|---|---|---|---|---|
| 五层结构：考试领域 → 知识模块 → AWS 服务/技术 → 子功能/组件 → 原理与考试场景 |  |  |  |  |  |
| 领域 | 权重 | 学习目标 | 建议掌握内容 | 优先级 | 学习状态 |
| Domain 1：SDLC 自动化 | 22% | 建立从代码提交到生产发布的自动化交付能力 | CodePipeline、CodeBuild、CodeDeploy、CodeConnections、CodeArtifact、ECR、自动化测试分层、部署策略、Elastic Beanstalk、ECS 与 SAM 渐进部署、分支策略、流水线安全与回滚 | 高 | 未开始 |
| Domain 2：配置管理与基础设施即代码 | 17% | 用代码定义并持续维持基础设施的期望状态 | CloudFormation 与 StackSets、自定义资源与辅助脚本、UpdatePolicy、Hooks、CDK、Systems Manager、AppConfig、Parameter Store、Secrets Manager、Image Builder、Service Catalog、Organizations 与 Control Tower、IaC 测试 | 高 | 未开始 |
| Domain 3：弹性云方案 | 15% | 设计可扩缩、可隔离、可容灾的云架构 | 多可用区与多区域、Route 53 与 ARC、负载均衡、Auto Scaling、容器与无服务器弹性、队列解耦、缓存与 CDN、数据库故障转移、S3 复制、AWS Backup、Elastic Disaster Recovery、混沌工程 | 高 | 未开始 |
| Domain 4：监控与日志 | 15% | 建立指标、日志、追踪与告警的可观测体系 | CloudWatch 指标、代理、异常检测与指标流、CloudWatch Logs 与实时日志管道、日志加密、CloudTrail、X-Ray、容器可观测性、跨账户可观测性、SLI/SLO、健康检查、日志成本 | 高 | 未开始 |
| Domain 5：事件与事故响应 | 14% | 把告警转化为可执行、可复盘的事故响应 | EventBridge、AWS Health、Kinesis、Lambda、Step Functions、Config 自动修复、Run Command 与 Session Manager、OpsCenter、Incident Manager、容器与 Auto Scaling 排障、服务配额、安全事件响应、DR 演练 | 高 | 未开始 |
| Domain 6：安全与合规 | 17% | 以最小权限、可审计、可验证的方式满足合规要求 | IAM、Identity Center、Access Analyzer、跨账户角色、Secrets Manager、KMS、ACM、S3 数据保护、Macie、Config、Security Hub、安全组与网络 ACL、WAF、Shield、Network Firewall、Inspector、Patch Manager | 高 | 未开始 |
| 使用说明 |  |  |  |  |  |
| 五层结构自上而下阅读：考试领域确定权重与方向，知识模块完成归类，AWS 服务/技术是复习单元，L4 列出关键组件，L5 给出原理与考试场景。 |  |  |  |  |  |
| 每行先读功能说明建立概念，再读 DOP-C02 考试判断点掌握题干线索与干扰项，最后用易混淆概念完成辨析。 |  |  |  |  |  |
| 用表头筛选器按知识模块、学习优先级、学习状态检索；学习状态与个人笔记可自行更新，便于第二轮查漏补缺。 |  |  |  |  |  |
| DOP-C02 考试形式：75 题（65 题计分），180 分钟，1000 分制，750 分通过；题型为单选与多选。 |  |  |  |  |  |
| AWS 服务与功能持续演进，考试范围以官方考试指南与最新文档为准；本知识库不替代官方文档。 |  |  |  |  |  |
| 2026-12-28 练习复盘强化入口 |  |  |  |  |  |
| • 本次练习存档实际：已答 239 / 未答 238（477 题），正确率 52.3%；安全与合规最低 39.7%。 |  |  |  |  |  |
| • 新增工作表 11–17：11_练习复盘总览、12_高频错误排名、13_错题清单、14_未覆盖新考点、15_新考点专项题、16_易混服务对比、17_脑图与使用指南。 |  |  |  |  |  |
| • 各领域工作表已按颜色高亮：红=高频错误，橙=有错/薄弱，黄=未作答且已答未覆盖的新考点，蓝=低覆盖预警；个人笔记列写明统计与指引。 |  |  |  |  |  |
| • 文字/脑图辅助材料在 复习强化/ 目录：01 高频错题复盘、02 易混服务对比、03 新考点评估、04 脑图、05 复习脑图.html、独立复盘工作簿。 |  |  |  |  |  |
| 最新进度（2027-01-01） |  |  |  |  |  |
| 全部 477/477 完成：241 对 / 236 错（正确率 50.5%），标记 84。最新复盘见工作表 14_2027-01-01完成总览、15_全部477题状态与错题核查；11-13 为参考/速查表；历史快照见 archive 文档。 |  |  |  |  |  |

## 01_SDLC自动化

| 考试领域 | 领域权重 | 知识模块 | AWS 服务/技术 | 英文名称 | L4 子功能/组件 | 功能说明 | L5 技术原理/关键知识 | 关键配置/术语 | 典型业务场景 | DOP-C02 考试判断点 | 易混淆概念/区别 | 学习优先级 | 范围/版本备注 | 学习状态 | 个人笔记 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Domain 1：SDLC 自动化 | 22% | 持续集成与交付 | CodePipeline 流水线编排 | AWS CodePipeline | 阶段与动作、运行顺序、制品桶、手动审批、V2 触发器、执行模式 | CodePipeline 是托管的持续交付编排服务，把源码、构建、测试、部署串成阶段化流水线。每个阶段包含一个或多个动作，动作按 runOrder 分组并行或串行执行，阶段之间通过 S3 制品桶传递输入输出，任一动作失败即中止后续阶段。 | 流水线由源、构建、测试、部署等阶段组成，动作类型包括 CodeCommit、CodeBuild、CodeDeploy、CloudFormation、Lambda 调用与 Manual Approval。V2 流水线支持推送、拉取请求与定时触发，执行模式可选排队、替代或并行。跨区域动作依赖制品桶复制，跨账户需在目标账户建角色并授予制品桶与 KMS 密钥权限。 | Stage、Action、runOrder、Artifact Store、Manual Approval、Pipeline V2、Execution Mode、SUPERSEDED、Cross-Region Action | 团队要把 GitHub 提交自动构建并部署到测试与生产两个账户，且生产发布需要负责人审批。 | 题干出现阶段编排、审批卡点、跨账户部署、流水线并发执行选 CodePipeline；排错先看动作日志与制品桶权限，再看角色信任策略，最后看 KMS 密钥策略。 | CodePipeline 只负责编排与状态流转，实际构建在 CodeBuild、部署在 CodeDeploy，三者不要混选。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜高频错误】已答 10 错 5 正确率 50.0%；未答 5。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 1：SDLC 自动化 | 22% | 持续集成与交付 | CodeBuild 构建与测试自动化 | AWS CodeBuild | buildspec 阶段、构建环境、测试报告、缓存、VPC 配置、敏感变量 | CodeBuild 是无服务器的托管构建服务，按 buildspec.yml 定义的阶段执行编译、单元测试、静态扫描与打包，构建环境由 AWS 托管或自定义镜像提供，按实际构建分钟计费，无需维护构建机。 | buildspec 分 install、pre_build、build、post_build 四个阶段，支持 artifacts、cache、reports 与环境变量。敏感变量用 parameter-store 或 secrets-manager 引用，避免写进明文。构建 Docker 镜像需开启 privilegedMode；访问私有资源需配置 vpcConfig。缓存可选 S3 或本地，超时默认六十分钟、最长三十六小时。测试报告可生成 JUnit 或覆盖率格式并在控制台展示。 | buildspec.yml、phases、artifacts、cache、reports、privilegedMode、vpcConfig、parameter-store、secrets-manager、Compute Type | 每次提交要跑单元测试、生成测试报告并把 jar 包上传到 S3，供后续部署阶段使用。 | 题干出现 buildspec、构建阶段、构建缓存、测试报告、构建镜像选 CodeBuild；构建超时先查 timeoutInMinutes 与 VPC 配置，拉取私有镜像失败先查 ECR 权限与 NAT，缓存未命中查 S3 缓存桶权限。 | CodeBuild 负责构建与测试，CodeDeploy 负责把制品部署到实例或服务，构建成功不等于部署成功。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜有错/薄弱】已答 6 错 2 正确率 66.7%；未答 6。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 1：SDLC 自动化 | 22% | 持续集成与交付 | CodeDeploy 部署与生命周期钩子 | AWS CodeDeploy | AppSpec、部署组、部署配置、生命周期钩子、自动回滚、修订版本 | CodeDeploy 把应用版本自动部署到 EC2 实例、Lambda 函数或 ECS 服务，通过 AppSpec 描述制品位置与生命周期钩子，配合部署组和部署配置控制发布节奏，并在失败时按策略回滚，保证发布可控。 | EC2 部署的 AppSpec 包含 files、permissions 与 hooks；钩子依次为 BeforeInstall、AfterInstall、ApplicationStart、ValidateService，蓝绿场景另有流量阻断与放行钩子。Lambda 钩子是 BeforeAllowTraffic 与 AfterAllowTraffic。部署组绑定实例标签、Auto Scaling 组或 ECS 服务，回滚可设为失败时自动或基于 CloudWatch 告警触发。部署配置决定每次替换多少实例与停止条件，发布过程中可在控制台查看实例级进度。 | AppSpec、Deployment Group、Deployment Configuration、Lifecycle Hooks、ValidateService、Auto Rollback、Alarm-Based Rollback、Revision | 一个运行在 Auto Scaling 组上的 Java 应用需要分批停机更新，并在健康检查失败时自动退回上一版本。 | 题干出现 AppSpec、生命周期钩子、部署组、分批停机上部署选 CodeDeploy；钩子脚本失败先看实例上的部署日志与 CodeDeploy Agent 状态，再看实例角色能否读取制品桶。 | CodeDeploy 只管部署执行与流量切换，不管构建；CodePipeline 可以调用它，但本身不执行部署脚本。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜高频错误】已答 11 错 5 正确率 54.5%；未答 8。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 1：SDLC 自动化 | 22% | 持续集成与交付 | CodeDeploy 与 Auto Scaling 组集成 | CodeDeploy Integration with EC2 Auto Scaling | 部署组关联 Auto Scaling 组、扩容自动部署、启动生命周期钩子、扩缩进程挂起、终止钩子、蓝绿复制组 | CodeDeploy 部署组可以直接关联 Auto Scaling 组，新扩出的实例会通过生命周期钩子自动安装最近一次成功的修订版本，保证弹性扩容后的实例与集群其余部分版本一致；蓝绿部署还能自动复制原 Auto Scaling 组生成替换环境。 | 关联后 CodeDeploy 在 Auto Scaling 组上注册启动生命周期钩子，实例先完成部署再投入服务，部署失败则实例被终止并重新拉起。若发布进行中发生扩容，新实例拿到的是上一次成功的修订而非正在发布的版本，官方建议发布期间挂起扩缩进程，或发布后再部署一次。终止钩子让缩容实例先执行 ApplicationStop 再终止。蓝绿模式可自动复制 Auto Scaling 组作为替换环境。 | Auto Scaling Group Association、Launch Lifecycle Hook、Termination Hook、Last Successful Revision、Suspend Processes、Copy Auto Scaling Group、BlueGreenDeploymentConfiguration、CodeDeploy Agent | Auto Scaling 组在发布窗口内因流量上涨扩容，新实例跑的却是旧版本，线上出现新旧版本混跑。 | 题干出现扩容后实例版本不一致、发布中触发扩容，答案是发布期间挂起扩缩进程或发布后重新部署；出现新实例反复启动又被终止，先查 CodeDeploy 钩子部署是否失败；缩容前需要优雅停服选终止钩子。 | 用户数据脚本只在启动时执行且不回传部署结果，CodeDeploy 生命周期钩子能把部署成败纳入实例是否投入服务的判定。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜有错/薄弱】已答 1 错 1 正确率 0.0%；未答 3。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 1：SDLC 自动化 | 22% | 自动化测试 | 流水线自动化测试分层 | Automated Testing in CI/CD Pipelines | 单元测试、集成测试、验收与界面测试、安全扫描、负载测试、覆盖率报告、退出码门禁 | 自动化测试按反馈速度与成本分层放进流水线：提交与拉取请求阶段跑单元测试与静态扫描，部署到临时或测试环境后跑集成、验收与界面测试，预生产阶段跑负载与性能测试，任何一层失败都应阻断制品继续晋级到下一环境。 | CodeBuild 以命令退出码判定成败，任一命令返回非零即令该阶段失败，因此测试框架必须在用例失败时返回非零。reports 段可上传 JUnit、Cucumber 等测试报告与 JaCoCo、Cobertura 等覆盖率报告，覆盖率门槛需在构建命令中判断。批量构建可用构建矩阵或构建图并行跑多套测试。流水线可用 Lambda 调用动作或 CodeBuild 对已部署环境做冒烟与接口测试，负载测试可用 Distributed Load Testing on AWS 方案，代码审查可接 CodeGuru Reviewer。 | Unit Test、Integration Test、Acceptance Test、UI Test、SAST、DAST、Exit Code、Report Group、Code Coverage、Batch Build、Build Matrix、Distributed Load Testing on AWS、Amazon CodeGuru Reviewer | 团队希望拉取请求阶段几分钟内给出单元测试结果，合并后再在临时环境跑完整集成测试，覆盖率低于门槛时禁止合并。 | 题干出现拉取请求触发测试、测试报告与覆盖率展示选 CodeBuild 报告组；测试失败流水线却继续，先查测试命令是否返回非零退出码；出现大规模压测选分布式负载测试方案；快测试放前段、慢测试放后段是正确的分层思路。 | 单元测试验证代码逻辑无需部署，集成与验收测试需要真实环境；压测验证容量上限，混沌实验验证故障恢复，两者目的不同。 | 高 | Amazon CodeGuru Reviewer 自 2025 年 11 月 7 日起不再接受新的仓库关联，CodeGuru Security 已于 2025 年 11 月下线；题目中的自动代码审查与安全扫描可按通用 SAST 环节理解。 | 未开始 |  |
| Domain 1：SDLC 自动化 | 22% | 部署策略 | 蓝绿金丝雀滚动与全量部署 | Deployment Strategies | 全量、滚动、蓝绿、金丝雀、线性放量、流量权重、回滚路径 | 部署策略决定新版本如何替换旧版本：全量一次性切换最快但风险最高，滚动按批次替换，蓝绿先建新环境再切流量，金丝雀先放少量流量验证再逐步放大，线性则按固定间隔匀速放量。 | CodeDeploy 内置配置包括 AllAtOnce、HalfAtATime、OneAtATime，以及五分钟百分之十、十五分钟百分之十等金丝雀配置，和每分钟、每两分钟、每三分钟、每十分钟放量百分之十的线性配置。蓝绿依赖两个目标组与负载均衡器，切换后保留旧环境便于快速回滚。Lambda 用别名加权路由实现金丝雀，API Gateway 用阶段金丝雀按百分比分流。 | Blue/Green、Canary、Linear、Rolling、All-at-once、Canary10Percent5Minutes、Linear10PercentEvery1Minute、Traffic Shifting、Alias Weighted Routing | 支付服务要求新版本先承接百分之十流量观察十分钟，指标正常后再全量，异常时秒级回退。 | 题干出现先少量流量、观察后放量选金丝雀；出现两套环境、切 DNS 或负载均衡选蓝绿；出现按批次替换同一批实例选滚动；出现停机最短、可接受风险选全量。 | 蓝绿是环境级切换，可整体回退；金丝雀是流量级渐进，回退只需把权重调回零。 | 高 |  | 未开始 |  |
| Domain 1：SDLC 自动化 | 22% | 部署策略 | 可变与不可变部署模式 | Mutable vs Immutable Deployment | 就地更新、替换式更新、不可变实例、实例刷新、黄金镜像、状态外置、共享存储 | 可变部署在原有服务器上就地升级软件，速度快、成本低，但容易产生配置漂移且回滚困难；不可变部署每次都用新镜像或新实例替换旧实例，环境一致、回滚即切回旧资源，代价是发布更慢并需要临时额外容量。 | 就地更新常见于 CodeDeploy 就地部署、SSM Run Command 或配置管理工具；不可变方式包括烘焙新 AMI 后做 Auto Scaling 实例刷新、CloudFormation 替换式更新、Beanstalk 不可变部署与容器镜像替换。不可变的前提是把状态移出实例：会话放 ElastiCache 或 DynamoDB，文件放 S3 或 EFS，数据库独立部署。EBS 卷绑定单个可用区，多实例跨可用区共享文件应选 EFS。实例刷新可设最小健康百分比、检查点与跳过匹配实例，并支持失败自动回滚。 | In-Place Deployment、Immutable Infrastructure、Instance Refresh、MinHealthyPercentage、Checkpoint、Skip Matching、Auto Rollback、Golden AMI、Amazon EFS、Externalized State | 生产实例长期就地打补丁导致配置各不相同，团队决定改为每次发布都烘焙新镜像并滚动替换全部实例。 | 题干出现消除配置漂移、环境一致、回滚即替换选不可变部署；出现发布最快、成本最低、可接受短暂不一致选就地更新；出现多实例共享上传文件选 EFS 而非 EBS；新 AMI 滚动上线选实例刷新。 | 不可变部署替换的是计算资源，数据层仍需独立管理；滚动更新可以是可变也可以是不可变，关键看是否就地修改。 | 高 |  | 未开始 |  |
| Domain 1：SDLC 自动化 | 22% | 部署策略 | Elastic Beanstalk 部署策略 | AWS Elastic Beanstalk Deployment Policies | 一次性、滚动、滚动加额外批次、不可变、流量拆分、蓝绿交换 URL、.ebextensions、平台钩子 | Elastic Beanstalk 托管应用运行环境并内置多种部署策略，从一次性全量更新到滚动、滚动加额外批次、不可变与流量拆分，团队按停机容忍度、容量要求、回滚速度与成本选择，无需自建部署脚本；蓝绿则通过克隆环境并交换 URL 实现。 | 一次性最快但会短暂停机；滚动按批次更新，期间容量下降；滚动加额外批次先扩出一批新实例保持满容量；不可变在临时 Auto Scaling 组中启动全新实例，健康后并入原组，回滚只需终止新实例；流量拆分把指定百分比流量导向新实例并在评估期观察。蓝绿需克隆环境后交换环境 URL，数据库应与环境解耦，否则删除旧环境会连带删库。 | All at once、Rolling、Rolling with additional batch、Immutable、Traffic Splitting、Evaluation Time、Swap Environment URLs、.ebextensions、.platform hooks、Saved Configuration、Worker Environment | 运行在 Elastic Beanstalk 上的订单服务要求发布期间容量不下降，且新版本失败时能最快回退。 | 题干出现不能降低容量选滚动加额外批次或不可变；出现最快回滚、新旧实例完全隔离选不可变；出现按百分比流量评估新版本选流量拆分；出现两个环境切换 CNAME 选蓝绿交换 URL；出现删除环境连带删库风险选把 RDS 解耦到环境之外。 | 不可变是同一环境内替换实例，蓝绿是两个独立环境交换域名；流量拆分按百分比放量，滚动按批次替换实例。 | 高 |  | 未开始 |  |
| Domain 1：SDLC 自动化 | 22% | 部署策略 | ECS 部署控制器与断路器 | Amazon ECS Deployment Controllers and Circuit Breaker | 滚动更新、最小健康百分比、最大百分比、部署断路器、告警回滚、CodeDeploy 蓝绿、原生蓝绿与渐进部署 | ECS 服务的发布方式由部署控制器决定：默认滚动更新按最小健康百分比与最大百分比替换任务，部署断路器在新任务持续无法达到稳定状态时自动停止并回滚；蓝绿可交给 CodeDeploy，也可使用 ECS 原生的蓝绿、线性与金丝雀策略。 | 最小健康百分比决定发布时至少保留多少运行任务，最大百分比决定最多可同时运行多少任务。断路器开启回滚后，新任务反复启动失败或健康检查不过时，服务回到上一次成功的部署；也可配置 CloudWatch 告警触发回滚。CodeDeploy 蓝绿使用生产与测试两个监听器和两个目标组，钩子包括 AfterAllowTestTraffic。ECS 原生蓝绿支持烘焙时间与 Lambda 生命周期钩子，钩子失败即回滚。 | Deployment Controller、Rolling Update、minimumHealthyPercent、maximumPercent、Deployment Circuit Breaker、Alarm-Based Rollback、CODE_DEPLOY、Test Listener、Bake Time、Lifecycle Hook、healthCheckGracePeriodSeconds | 新镜像因配置缺失导致任务启动即退出，服务一直卡在部署中，团队希望自动识别失败并回到上一版本。 | 题干出现部署卡住、任务反复启动失败要自动回滚选部署断路器并开启回滚；出现业务指标恶化时回滚选 CloudWatch 告警回滚；出现先经测试监听器验证再切生产流量选 CodeDeploy 蓝绿或 ECS 原生蓝绿；集群容量不足以多起任务时调低最小健康百分比。 | 断路器判断任务能否达到稳定状态，告警回滚判断业务指标是否恶化，两者可同时启用。 | 高 | ECS 原生蓝绿部署于 2025 年 7 月发布，原生线性与金丝雀策略于 2025 年 10 月发布；较早的题库通常只把 ECS 蓝绿与金丝雀归到 CodeDeploy。 | 未开始 |  |
| Domain 1：SDLC 自动化 | 22% | 部署策略 | SAM 与 Lambda 别名渐进部署 | AWS SAM and Lambda Alias Traffic Shifting | 函数版本、别名、加权路由、AutoPublishAlias、DeploymentPreference、流量前后钩子、告警回滚 | Lambda 版本是函数代码与配置的不可变快照，别名是指向版本的可变指针，可按权重把流量分到两个版本。SAM 模板声明 AutoPublishAlias 与 DeploymentPreference 后，会自动发布新版本并借助 CodeDeploy 按金丝雀或线性方式把别名流量逐步切到新版本。 | 每次发布生成递增版本号，加权别名的两个版本都必须是已发布版本，不能指向 $LATEST，因此生产调用方应调用别名。DeploymentPreference 的 Type 可选 Canary10Percent5Minutes、Linear10PercentEvery1Minute、AllAtOnce 等，Alarms 指定 CloudWatch 告警，任一告警触发即回滚；Hooks 中的 PreTraffic 与 PostTraffic 指向验证函数，函数必须回调 CodeDeploy 报告成功或失败。SAM 用 sam build 与 sam deploy 打包部署，转换后本质仍是 CloudFormation 栈。预置并发配置在别名或版本上，切换前要确保新版本已预热。 | Lambda Version、Alias、$LATEST、Routing Config、AutoPublishAlias、DeploymentPreference、Canary10Percent5Minutes、PreTraffic Hook、PostTraffic Hook、PutLifecycleEventHookExecutionStatus、sam deploy | 无服务器订单接口每次发布都要先放百分之十流量观察五分钟，期间错误率告警触发即自动退回旧版本。 | 题干出现 Lambda 渐进发布并按告警自动回滚选 SAM DeploymentPreference 加 CodeDeploy；出现切流量前先跑验证函数选 PreTraffic 钩子；调用方直接用 $LATEST 无法灰度，应改为调用别名；手工灰度可直接给别名设置附加版本权重。 | 版本不可变而别名可变；别名权重是分流机制，CodeDeploy 负责按配置自动调整权重并在告警时回滚。 | 高 |  | 未开始 |  |
| Domain 1：SDLC 自动化 | 22% | 制品与依赖 | CodeArtifact 制品仓库 | AWS CodeArtifact | 域与仓库、上游代理、外部连接、授权令牌、包版本、仓库策略 | CodeArtifact 是托管的软件包仓库，支持 npm、PyPI、Maven、NuGet 等格式，可作为公共源的上游代理并缓存依赖，让构建在私有网络内稳定拉包，同时统一管控包的发布、访问权限与审计。 | 结构为域到仓库再到包，仓库可配置上游仓库与外部连接，形成链式代理。构建工具通过临时授权令牌访问，令牌默认十二小时过期，用 get-authorization-token 获取。跨账户访问需仓库策略授权，跨区域可配置复制。发布私有包用 twine、npm publish 或 mvn deploy，配合版本不可变策略防止覆盖。 | Domain、Repository、Upstream、External Connection、Authorization Token、Repository Policy、npm、PyPI、Maven、Package Version | 构建环境无公网出口，需要缓存 PyPI 依赖并托管公司内部 Python 包，同时限制只有 CI 角色可发布。 | 题干出现私有包仓库、代理公共依赖、构建断网拉包、统一包权限选 CodeArtifact；令牌过期导致 401 时重新获取授权令牌，跨账户失败先查仓库策略与 KMS。 | CodeArtifact 存源码依赖包，ECR 存容器镜像，S3 存通用构建产物，三者用途不同。 | 中 |  | 未开始 | 【2026-12-28 练习复盘｜高频错误】已答 5 错 4 正确率 20.0%；未答 5。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 1：SDLC 自动化 | 22% | 制品与依赖 | Amazon ECR 容器镜像仓库 | Amazon Elastic Container Registry | 私有与公有仓库、镜像扫描、跨区域复制、生命周期策略、不可变标签 | Amazon ECR 是托管的容器镜像仓库，支持私有与公有仓库、镜像扫描、跨区域与跨账户复制、生命周期策略和不可变标签，配合 ECS、EKS 与 Lambda 完成镜像分发与版本追溯，是容器交付链路的中心。 | 推送镜像前先登录 registry，再执行推送。基础扫描在推送时检查已知漏洞，增强扫描由 Inspector 持续评估操作系统与语言包。跨账户拉取需仓库策略授予批量获取镜像与下载层权限，跨区域复制用 replication configuration。生命周期策略按数量或时间清理旧镜像，标签不可变可防止覆盖已发布版本。 | Repository Policy、Image Scanning、Enhanced Scanning、Immutable Tags、Lifecycle Policy、Replication Configuration、Pull Through Cache | 多区域部署的 ECS 服务需要把同一镜像自动复制到三个区域，并阻止覆盖已上线镜像的 latest 标签。 | 题干出现容器镜像仓库、跨区域复制镜像、镜像漏洞扫描、镜像标签不可变选 ECR；拉取失败先查仓库策略与执行角色，再查 VPC 端点或 NAT。 | ECR 管镜像分发，CodeBuild 负责构建镜像，CodeDeploy 负责把新镜像部署到 ECS 服务。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜有错/薄弱】已答 5 错 3 正确率 40.0%；未答 4。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 1：SDLC 自动化 | 22% | 代码与分支 | Git 分支策略与 Trunk-based 开发 | Branching Strategy | 主干开发、特性分支、特性开关、GitFlow、拉取请求门禁、语义化版本 | 分支策略规定代码如何合并与发布。Trunk-based 让开发者频繁向主干提交小改动，配合特性开关隐藏未完成功能；GitFlow 用长期存在的开发、发布与热修复分支隔离发布，合并链长、集成反馈慢。 | Trunk-based 要求短生命周期分支、每次合并触发流水线、用特性开关控制可见性，主干始终可发布，减少长期分支的合并冲突。GitFlow 适合版本化交付与多版本并行维护，但热修复需要同时合回多个分支。考试常考分支模型与流水线触发的关系：拉取请求触发构建与审查门禁，合并到主干触发部署，标签触发生产发布。 | Trunk-based Development、Feature Branch、Feature Flag、GitFlow、Pull Request、Merge Gate、Semantic Versioning、Release Branch | 团队从季度发布转为每周多次发布，需要缩短分支寿命并让每次合并都经过自动化测试门禁。 | 题干出现频繁集成、短分支、特性开关、主干随时可发布选 Trunk-based；出现开发发布热修复多分支并行维护选 GitFlow；问如何减少合并冲突优先选短分支加频繁合并。 | Trunk-based 靠特性开关隔离未完成代码，GitFlow 靠分支隔离，前者集成频率更高。 | 中 |  | 未开始 | 【2026-12-28 练习复盘｜未覆盖新考点】本次未作答 1 题（几乎全未覆盖，已答题中未出现）：156。见 14_未覆盖新考点 / 15_新考点专项题。 |
| Domain 1：SDLC 自动化 | 22% | 代码与分支 | 源码仓库与 CodeConnections 集成 | Source Repositories and AWS CodeConnections | CodeCommit 仓库、CodeConnections 连接、GitHub 与 GitLab、触发器过滤、完整克隆、拉取请求构建、审批规则 | 流水线的源可以是 CodeCommit、S3、ECR，或经 AWS CodeConnections 接入的 GitHub、GitLab、Bitbucket 等第三方仓库。连接资源由管理员在控制台完成一次授权握手后，可被 CodePipeline、CodeBuild 等多个服务复用，避免在流水线或构建脚本中保存个人访问令牌。 | 连接创建后处于待定状态，需在控制台完成第三方应用授权才可用；自托管 GitLab 或 GitHub Enterprise Server 需创建主机资源。V2 流水线触发器可按分支、文件路径、标签与拉取请求事件过滤。源动作默认只输出代码压缩包，需要 git 元数据时选完整克隆，由 CodeBuild 借连接权限拉取。CodeBuild 可用 Webhook 对拉取请求自动构建。CodeCommit 可用审批规则模板强制合并前审批，用 IAM 条件限制向主干推送。 | AWS CodeConnections、Connection、Host、CodeStarSourceConnection、Full Clone、Trigger Filter、Webhook、AWS CodeCommit、Approval Rule Template、codecommit:References、Git Sync | 公司代码托管在 GitHub，安全团队要求流水线不保存个人访问令牌，且只有修改 services 目录的合并才触发生产流水线。 | 题干出现 GitHub 或 GitLab 接入流水线且不保存令牌选 CodeConnections；连接一直处于待定状态需在控制台完成握手；需要 git 历史或标签选完整克隆；按目录或分支触发选 V2 触发器过滤；限制直接推送主干选 IAM 条件或审批规则。 | CodeConnections 负责与第三方仓库的授权连接，CodePipeline 负责编排；GitHub Actions 用 OIDC 联合是反方向，由外部调用 AWS。 | 高 | AWS CodeStar Connections 于 2024 年更名为 AWS CodeConnections，CodeStar 服务本身已于 2024 年 7 月停止；CodeCommit 曾于 2024 年 7 月停止接纳新客户，2025 年 11 月 24 日 AWS 宣布其恢复完全正式可用。现行考纲的服务清单未单列 CodeCommit。 | 未开始 | 【2026-12-28 练习复盘｜有错/薄弱】已答 1 错 1 正确率 0.0%；未答 9。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 1：SDLC 自动化 | 22% | 流水线安全 | 跨账户流水线与审批门禁 | Cross-Account Pipeline and Approval | 跨账户角色、制品桶策略、KMS 密钥策略、人工审批、SNS 通知、审批结果权限 | 多账户环境下，流水线通常在工具账户运行，把制品发布到测试、生产账户。跨账户发布依靠 AssumeRole 切换角色、S3 制品桶跨账户授权和 KMS 密钥策略，再叠加人工审批动作控制生产变更。 | CodePipeline 的服务角色只能访问本账户资源，跨账户部署要在目标账户创建信任该角色的 IAM 角色，并在流水线动作中指定 RoleArn。制品桶需允许目标账户角色读取，KMS 密钥策略需同时授权两地角色，否则会报拒绝访问。人工审批动作会暂停执行并发送 SNS 通知，审批人需具备提交审批结果权限，可配置超时自动拒绝，通知可经 SNS 转发到 Chatbot。 | Cross-Account Role、AssumeRole、RoleArn、Artifact Bucket Policy、KMS Key Policy、Manual Approval、PutApprovalResult、SNS Notification | 安全团队要求生产部署必须由值班负责人在聊天工具中确认，且流水线运行在独立的工具账户。 | 题干出现工具账户部署到业务账户、生产前人工确认、审批超时选跨账户角色加 Manual Approval；拒绝访问先查目标角色信任策略，再查制品桶与 KMS 密钥策略。 | 跨账户角色解决权限切换，资源策略解决桶与密钥的访问授权，两者缺一不可。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜高频错误】已答 4 错 3 正确率 25.0%；未答 2。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 1：SDLC 自动化 | 22% | 基础设施流水线 | 基础设施变更流水线与回滚 | Infrastructure Pipeline and Rollback | 变更集、执行变更集、能力声明、栈回滚、继续回滚、制品与模板版本 | 基础设施流水线把 CloudFormation 或 CDK 的模板变更纳入与应用相同的持续交付流程，先创建变更集预览影响，再经审批执行，失败时自动回滚到上一个稳定栈状态。 | 典型阶段为源、合成构建、创建变更集、审批、执行变更集。CloudFormation 动作需要 IAM 或命名 IAM 能力声明，失败时默认回滚；更新回滚失败需用 continue-update-rollback 跳过问题资源。CDK Pipelines 通过自变更流水线在模板变化时更新自身。回滚要区分应用版本回退与基础设施回退，数据库迁移需保持向后兼容。 | CreateChangeSet、ExecuteChangeSet、CAPABILITY_IAM、Rollback、UPDATE_ROLLBACK_FAILED、ContinueUpdateRollback、CDK Pipelines、Self-Mutation | 网络团队的 VPC 模板要经过变更集评审后才能执行，执行失败必须自动恢复到变更前状态。 | 题干出现模板变更预览、基础设施审批、栈更新失败自动恢复选变更集加回滚；卡在更新回滚失败时用继续回滚并指定跳过资源。 | 变更集只做预览不执行，执行后才可能触发回滚；应用回滚靠 CodeDeploy，基础设施回滚靠 CloudFormation。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜有错/薄弱】已答 1 错 1 正确率 0.0%；未答 2。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |

## 02_配置管理与IaC

| 考试领域 | 领域权重 | 知识模块 | AWS 服务/技术 | 英文名称 | L4 子功能/组件 | 功能说明 | L5 技术原理/关键知识 | 关键配置/术语 | 典型业务场景 | DOP-C02 考试判断点 | 易混淆概念/区别 | 学习优先级 | 范围/版本备注 | 学习状态 | 个人笔记 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Domain 2：配置管理与基础设施即代码 | 17% | CloudFormation | CloudFormation 模板与栈 | AWS CloudFormation | 模板段、内在函数、依赖声明、删除策略、栈策略、终止保护 | CloudFormation 用声明式模板描述一组 AWS 资源，把模板提交后形成一个栈，由服务按依赖关系创建、更新或删除资源，实现基础设施的可重复部署与版本化管理，降低手工操作风险。 | 模板包含资源、参数、映射、条件、输出与元数据等段，常用内在函数有 Ref、GetAtt、Sub、Join、ImportValue、FindInMap 与 If。DependsOn 显式声明依赖，DeletionPolicy 可取保留、快照或删除，UpdateReplacePolicy 控制替换时的旧资源处置。栈策略、终止保护与回滚触发器用于约束变更风险，并支持资源导入与模块复用。 | Resources、Parameters、Mappings、Conditions、Outputs、Ref、Fn::GetAtt、Fn::Sub、DependsOn、DeletionPolicy、Stack Policy、Termination Protection | 需要把一套包含 VPC、子网、安全组与 RDS 的环境模板化，在多个区域重复创建相同架构。 | 题干出现模板、栈、资源依赖、删除时保留数据选 CloudFormation；循环依赖先查 DependsOn 与安全组互相引用，删除失败先查删除策略与栈策略，模板校验失败先看资源属性与区域支持。 | 模板是声明文件，栈是模板的一次实例化；同一模板可创建多个互不影响的栈。 | 高 |  | 未开始 |  |
| Domain 2：配置管理与基础设施即代码 | 17% | CloudFormation | 变更集与嵌套栈 | Change Sets and Nested Stacks | 变更预览、资源动作、替换标记、父子栈传参、跨栈导出引用 | 变更集用于在真正执行前预览栈更新会新增、修改或删除哪些资源；嵌套栈把大模板拆成可复用的子栈，由父栈通过栈资源类型引用并传递参数。 | 创建变更集后对比变更列表，可看到资源动作与替换标记，确认无误再执行。嵌套栈的父栈把参数传给子栈，子栈输出可通过 GetAtt 读取；子栈不能脱离父栈单独更新。跨栈引用用导出与导入，但被引用的输出无法在仍被使用时删除。拆分可规避单模板资源数量与维护复杂度问题。 | Change Set、Changes、Replacement、AWS::CloudFormation::Stack、Nested Stack、Export、Fn::ImportValue、Cross-Stack Reference | 一个模板已包含上百个资源，需要拆分为网络、数据库、应用三个子栈，并让应用栈引用数据库端点。 | 题干出现更新前预览影响、显示资源替换选变更集；出现模板拆分复用、父子栈传参选嵌套栈；删除失败提示导出被使用先删引用方。 | 变更集是预览机制，漂移检测是对比实际配置，两者都不自动修复资源。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜低覆盖预警】已答 1/4，未答 3，正确率 100.0%。建议补做剩余题并验证。 |
| Domain 2：配置管理与基础设施即代码 | 17% | CloudFormation | CloudFormation StackSets | AWS CloudFormation StackSets | 栈实例、服务管理权限、自管理权限、组织单元、并发与容错、自动部署 | CloudFormation StackSets 把同一模板部署到多个账户和多个区域，由管理账户统一创建、更新和删除栈实例，适合组织级的基线、日志与安全工具统一分发，避免逐账户重复操作。 | 权限模式分自管理与服务管理，前者在目标账户手动建角色，后者通过 Organizations 自动建角色。可指定目标账户、组织单元与区域，设置最大并发数或百分比，用容错度控制失败容忍。启用自动部署后，新加入组织单元的账户会自动获得栈实例。更新时可只更新部分账户或区域，删除时可选保留栈。 | StackSet、Stack Instance、Service-Managed Permissions、Self-Managed Permissions、Organizational Unit、MaxConcurrentPercentage、FailureTolerance、Auto Deployment | 企业要在全部成员账户的每个区域部署统一的 CloudTrail 与 GuardDuty 基线，新账户加入后自动补齐。 | 题干出现多账户多区域统一部署、新账户自动补齐、按组织单元下发选 StackSets；部署失败先查目标账户角色信任与并发、容错设置。 | StackSets 管跨账户跨区域复制，嵌套栈管单账户内模板拆分，两者解决的不是同一问题。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜高频错误】已答 3 错 2 正确率 33.3%；未答 2。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 2：配置管理与基础设施即代码 | 17% | CloudFormation | CloudFormation 自定义资源、宏与模块 | CloudFormation Custom Resources, Macros and Modules | Lambda 支持的自定义资源、ServiceToken、请求类型、响应 URL、宏与转换、模块、注册表扩展 | 原生资源类型无法满足需求时，CloudFormation 提供三类扩展：自定义资源在栈操作时调用 Lambda 或 SNS 执行任意逻辑，宏在部署前改写模板片段，模块把常用资源组合注册为可复用组件，让模板覆盖查询外部值、清空桶、标准化组件等复杂场景。 | 自定义资源用 Custom 前缀类型声明，ServiceToken 指向 Lambda 函数或 SNS 主题，栈在创建、更新、删除时分别发送 Create、Update、Delete 请求，处理方必须向预签名 S3 URL 回传 SUCCESS 或 FAILED 及物理 ID。若函数异常而未回传，栈会一直等待到超时才失败，删除时也可能卡住，因此代码要捕获所有异常并始终响应。宏通过 Transform 引用，AWS::Serverless 与 AWS::Include 是官方提供的转换，自定义宏由 Lambda 处理模板。模块在注册表中以 MODULE 类型发布，可内嵌组织标准配置。 | Custom::Resource、AWS::CloudFormation::CustomResource、ServiceToken、cfn-response、Pre-signed URL、PhysicalResourceId、Transform、AWS::Serverless、AWS::Include、Macro、Module、CloudFormation Registry | 删除栈时需要先清空 S3 桶中的对象，否则桶无法删除，团队希望把清理逻辑写进模板本身。 | 题干出现模板中执行自定义逻辑、查询最新 AMI、删除前清空桶选 Lambda 自定义资源；栈长时间卡在创建中或删除中，先查自定义资源函数是否回传响应；出现部署前批量改写模板选宏；出现组织标准组件复用选模块。 | 自定义资源在部署时执行逻辑，宏在部署前改写模板文本，模块只做资源组合复用而不执行代码。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜高频错误】已答 3 错 2 正确率 33.3%；未答 2。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 2：配置管理与基础设施即代码 | 17% | CloudFormation | cfn-init 与 cfn-signal 实例引导 | cfn-init, cfn-signal and CreationPolicy | AWS::CloudFormation::Init、配置集、cfn-init、cfn-signal、cfn-hup、CreationPolicy、WaitCondition | CloudFormation 辅助脚本让模板能声明实例内部的软件配置：cfn-init 读取元数据安装软件包、写文件、启动服务，cfn-signal 把配置结果回报给栈，cfn-hup 监听元数据变化并重新应用，从而确保资源在应用真正就绪后才算创建完成。 | Init 元数据按 packages、groups、users、sources、files、commands、services 的顺序执行，可用 configSets 控制多组配置的次序。用户数据中先调用 cfn-init，再把它的退出码交给 cfn-signal。实例或 Auto Scaling 组上的 CreationPolicy 指定所需成功信号数量与超时，超时未收齐或收到失败信号时资源创建失败并触发回滚。WaitCondition 配合等待句柄，适合等待外部系统或非实例资源完成。cfn-hup 守护进程按间隔检查元数据更新并执行钩子动作，使更新栈后实例内配置随之改变。 | AWS::CloudFormation::Init、configSets、cfn-init、cfn-signal、cfn-hup、CreationPolicy、ResourceSignal、Count、Timeout、WaitCondition、WaitConditionHandle、UserData | 栈显示实例已创建完成，但应用实际上因软件安装失败没有启动，依赖它的资源已经开始部署。 | 题干出现资源创建完成但应用未就绪、需要等安装完成再继续选 CreationPolicy 加 cfn-signal；栈等待超时失败先查 cfn-signal 是否被调用、信号数量与实例能否访问 CloudFormation 端点；出现更新元数据后实例自动重新配置选 cfn-hup。 | CreationPolicy 挂在被等待的资源上，WaitCondition 是独立资源，可等待任意外部信号；用户数据只执行脚本，不会自动回报结果。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜未覆盖新考点】本次未作答 2 题（几乎全未覆盖，已答题中未出现）：80,196。见 14_未覆盖新考点 / 15_新考点专项题。 |
| Domain 2：配置管理与基础设施即代码 | 17% | CloudFormation | UpdatePolicy 与 Auto Scaling 组更新 | CloudFormation UpdatePolicy for Auto Scaling Groups | 滚动更新、替换更新、计划动作保护、批次大小、最少在役实例、等待信号、挂起进程、Lambda 别名更新 | UpdatePolicy 属性决定 CloudFormation 在 Auto Scaling 组的启动模板或子网等属性变化时如何处理现有实例：滚动更新分批替换组内实例，替换更新新建整个组并在成功后删除旧组，从而把基础设施层面的发布节奏直接写进模板。 | AutoScalingRollingUpdate 用 MaxBatchSize 控制每批数量，MinInstancesInService 保证在役实例下限，PauseTime 与 WaitOnResourceSignals 配合 cfn-signal 等待新实例就绪，SuspendProcesses 可在更新期间暂停健康检查替换等进程以免冲突，MinSuccessfulInstancesPercent 设定成功比例。AutoScalingReplacingUpdate 把 WillReplace 设为真时先建新组，新组达标后才删旧组，失败回滚只需删除新组，更安全但需要双倍容量。AutoScalingScheduledAction 防止更新把计划扩缩调整过的容量重置。CodeDeployLambdaAliasUpdate 用于 Lambda 别名的渐进流量切换。 | UpdatePolicy、AutoScalingRollingUpdate、MaxBatchSize、MinInstancesInService、PauseTime、WaitOnResourceSignals、SuspendProcesses、AutoScalingReplacingUpdate、WillReplace、AutoScalingScheduledAction、CodeDeployLambdaAliasUpdate | 用 CloudFormation 管理的 Web 集群要更新 AMI，要求始终至少两台实例在线，且新实例应用启动成功后才继续下一批。 | 题干出现模板更新 AMI 后分批替换且保留在役实例选 AutoScalingRollingUpdate 加 WaitOnResourceSignals；出现回滚最快、新旧组隔离选 AutoScalingReplacingUpdate；出现更新期间实例被误替换选 SuspendProcesses；只改了启动模板而现有实例不变，多半是没配 UpdatePolicy。 | CreationPolicy 管首次创建时等待信号，UpdatePolicy 管更新时如何替换，DeletionPolicy 管删除时如何处置资源。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜未覆盖新考点】本次未作答 1 题（几乎全未覆盖，已答题中未出现）：112。见 14_未覆盖新考点 / 15_新考点专项题。 |
| Domain 2：配置管理与基础设施即代码 | 17% | 漂移治理 | 配置漂移检测与治理 | Configuration Drift | 漂移状态、只读属性、带外修改、Config 规则、自动补救 | 配置漂移指栈的实际资源属性偏离模板定义，常由控制台手工修改、外部脚本变更或其他自动化造成。CloudFormation 漂移检测能识别差异，但只报告不修复，治理需配合 Config 规则与自动化补救。 | 对栈或单个资源执行漂移检测后，状态为已漂移、同步、未检查或未知；只比较模板中声明的属性，未声明属性与只读属性不参与。修复方式包括手工改回、重新部署模板、导入资源或重建栈。AWS Config 可持续记录资源配置变更，用托管规则或自定义规则检测不合规，并通过 SSM Automation 文档自动补救。 | Drift Detection、DRIFTED、IN_SYNC、NOT_CHECKED、Read-Only Properties、AWS Config、Config Rule、Remediation、SSM Automation | 安全审计发现有人手工把生产安全组的入站端口从 443 改成了全网开放，需要持续发现并自动改回。 | 题干出现实际配置与模板不一致、手工修改、持续合规选漂移检测加 Config 规则；注意漂移检测不自动修复，自动修复要选 Config 补救或 SSM Automation。 | 漂移检测是一次性对比，Config 是持续记录与合规评估，后者才能做自动补救。 | 高 |  | 未开始 |  |
| Domain 2：配置管理与基础设施即代码 | 17% | CDK | AWS CDK 与 CDK Pipelines | AWS Cloud Development Kit | 构造层级、合成、引导、工具包栈、自变更、阶段与波次、跨账户资产 | AWS CDK 用 TypeScript、Python、Java 等语言以代码方式定义基础设施，经合成生成 CloudFormation 模板后部署；CDK Pipelines 进一步把自变更流水线代码化，模板变化时自动更新流水线本身，让基础设施享有与应用相同的测试与审查流程。 | CDK 分原生资源、便捷封装与模式化组合三层。首次使用需引导，在账户与区域创建工具包栈，存放 S3 暂存桶、ECR 仓库与部署角色。CDK Pipelines 的流水线在合成后对比模板，若流水线定义变化会先自变更再继续。跨账户部署需在目标账户引导并信任工具账户，资产通过 S3 与 ECR 发布。 | Construct、L1/L2/L3、cdk synth、cdk bootstrap、CDKToolkit、Self-Mutation、Stage、Wave、Asset、Cross-Account Bootstrap | 平台团队希望用 Python 定义多账户部署流水线，并在流水线定义变更时自动更新自身。 | 题干出现用编程语言定义基础设施、生成 CloudFormation、流水线自更新选 CDK；部署报未引导或资产无法发布，先查目标账户工具包栈与信任关系。 | CDK 最终仍生成 CloudFormation 模板，不是绕过 CloudFormation 的另一套引擎。 | 高 |  | 未开始 |  |
| Domain 2：配置管理与基础设施即代码 | 17% | 配置管理 | Systems Manager Automation 与 State Manager | SSM Automation and State Manager | 自动化文档、执行角色、关联、计划、合规状态、维护窗口 | Systems Manager Automation 用文档定义一串可编排的运维步骤，支持审批、条件分支与跨资源批量执行；State Manager 则按计划或事件持续把关联应用到目标资源，维持期望配置并报告合规状态。 | 自动化文档用 schema 描述步骤、参数与输出，执行时可指定自动化角色，常见文档有运行补丁基线、更新 Linux 镜像与配置软件包。State Manager 关联可绑定实例 ID、标签或资源组，按 cron 或 rate 表达式运行，并报告合规状态。两者都依赖 SSM Agent 与实例配置文件权限，输出可写入 S3 或 CloudWatch Logs。 | Automation Document、schema 0.3、AutomationAssumeRole、Association、State Manager、Compliance、Run Command、Maintenance Window | 每天凌晨自动给所有带生产补丁组标签的实例安装安全补丁，并保留执行合规记录。 | 题干出现按计划持续应用配置、批量执行运维脚本、补丁基线选 State Manager 或 Automation；执行失败先查 SSM Agent 在线状态、实例角色权限、文档参数与输出桶。 | Run Command 是一次性远程执行，State Manager 是按计划维持状态，Automation 是可编排多步骤的流程。 | 高 |  | 未开始 |  |
| Domain 2：配置管理与基础设施即代码 | 17% | 配置管理 | AppConfig 配置与功能开关 | AWS AppConfig | 应用、环境、配置文件、功能开关、验证器、部署策略、烘焙时间、告警回滚、AppConfig 代理 | AWS AppConfig 是 Systems Manager 的配置发布能力，用来在不重新部署代码的情况下安全推送应用配置与功能开关。它在发布前做语法与语义校验，按策略逐步放量，并在 CloudWatch 告警触发时自动回滚，降低错误配置引发故障的风险。 | 配置按应用、环境、配置文件三级组织，内容可存于托管配置存储，或引用 S3、Parameter Store、Secrets Manager 等来源。配置文件分自由格式与功能开关两类。验证器可用 JSON Schema 或 Lambda 函数，校验不通过就不发布。部署策略定义放量比例、间隔与烘焙时间，预置策略包括一次性、线性与金丝雀等；环境绑定告警后，部署或烘焙期间告警即自动回滚。应用通过 AppConfig 代理或 Lambda 扩展拉取并在本地缓存配置。 | Application、Environment、Configuration Profile、Feature Flag、Hosted Configuration Store、Validator、JSON Schema、Deployment Strategy、Bake Time、AppConfig.Linear50PercentEvery30Seconds、AppConfig Agent、Lambda Extension | 新推荐功能要通过开关逐步开启，推送过程中错误率告警时立即回滚，且不能为此重新发布应用。 | 题干出现功能开关、运行时修改配置无需重新部署、错误配置自动回滚选 AppConfig；出现配置发布前校验选验证器；出现按比例逐步推送配置选部署策略；只需存取参数、不需要校验与放量时 Parameter Store 更简单。 | AppConfig 负责配置的受控发布与回滚，Parameter Store 负责存储参数，State Manager 负责维持实例上的期望状态。 | 高 | CloudWatch Evidently 已于 2025 年 10 月停止支持，官方建议功能开关迁移到 AppConfig；考纲仍列出的 OpsWorks 已于 2024 年 5 月终止服务，配置管理题优先考虑 Systems Manager 与 AppConfig。 | 未开始 |  |
| Domain 2：配置管理与基础设施即代码 | 17% | 参数与密钥 | Parameter Store 与 Secrets Manager | Parameter Store and Secrets Manager | 层级命名、标准与高级参数、SecureString、版本阶段、轮换、跨区域复制 | Parameter Store 集中存放配置参数与简单密钥，支持层级命名、版本与 SecureString 加密；Secrets Manager 面向数据库凭证、API 密钥等敏感信息，内置轮换、版本阶段与跨区域复制能力，两者都按需读取并支持加密存储。 | Parameter Store 分标准与高级层级，标准参数有大小与数量限制，高级参数支持更大容量与参数策略；SecureString 用 KMS 加密，读取时解密。Secrets Manager 用当前、待定与上一版本三个阶段支持轮换，轮换由 Lambda 函数完成，可设自动轮换天数或 cron 表达式。Secrets Manager 原生支持资源策略与跨区域复制；Parameter Store 仅高级参数可通过 RAM 共享。 | Parameter Store、SecureString、Advanced Tier、Parameter Policy、Secrets Manager、Rotation Lambda、AWSCURRENT、AWSPENDING、Replication | 应用需要读取数据库连接串，安全团队要求凭证每三十天自动轮换且应用无停机。 | 题干出现自动轮换、数据库凭证、跨区域复制选 Secrets Manager；出现层级化配置、功能开关、非敏感参数选 Parameter Store；成本敏感且无需轮换优先 Parameter Store，读取失败先查 KMS 解密权限。 | Parameter Store 不内置轮换，Secrets Manager 内置轮换；两者都能存密钥，但定位不同。 | 高 |  | 未开始 |  |
| Domain 2：配置管理与基础设施即代码 | 17% | 镜像与基线 | Golden AMI 与 EC2 Image Builder | Golden AMI and EC2 Image Builder | 配方、组件、基础设施配置、分发配置、构建计划、AMI 共享 | Golden AMI 是预装操作系统补丁、代理与安全基线后的标准镜像，新实例从它启动以保证环境一致；EC2 Image Builder 用管道自动构建、测试、分发和弃用镜像，替代手工维护与临时打补丁。 | Image Builder 管道由配方、基础设施配置与分发配置组成，配方定义父镜像、组件与存储，基础设施配置定义实例类型、子网与通知，分发配置定义目标区域、账户、AMI 名称与共享权限，可挂定期计划。构建在临时实例上执行组件文档，测试阶段可运行安全基线脚本。产物可跨账户共享、跨区域复制，构建完成后可把 AMI ID 写入 SSM 参数，供启动模板引用。 | Golden AMI、Image Builder Pipeline、Recipe、Component、Infrastructure Configuration、Distribution Configuration、AMI Sharing、SSM Parameter | 每次操作系统发布安全补丁后，要自动生成新镜像并让所有区域的启动模板引用最新版本。 | 题干出现标准化镜像、预装补丁与代理、镜像定期重建选 Image Builder；启动模板仍用旧 AMI 时先查 SSM 参数是否更新与启动模板版本，构建失败查组件脚本与构建角色权限。 | Golden AMI 是产物，Image Builder 是生产该产物的自动化管道，Packer 是第三方替代工具。 | 中 |  | 未开始 |  |
| Domain 2：配置管理与基础设施即代码 | 17% | IaC 测试 | IaC 测试与合规校验 | IaC Testing and Policy Validation | 静态检查、安全扫描、策略断言、合成阶段拦截、多区域集成测试 | IaC 测试在模板进入部署前做静态检查、安全扫描与策略校验，尽早发现语法错误、危险配置与不合规资源，避免把问题带到运行时之后。常用工具包括 cfn-lint、Checkov、cfn-nag、cfn-guard 与 cdk-nag。 | cfn-lint 校验模板语法、资源属性与最佳实践；Checkov 与 cfn-nag 基于规则检查公开桶、开放安全组、未加密卷等风险；cfn-guard 用策略即代码语言编写组织规则，可在流水线中执行校验。CDK 项目先合成再对生成模板跑上述工具，cdk-nag 可在合成阶段直接报错。taskcat 用于多区域多场景的集成测试。 | cfn-lint、Checkov、cfn-nag、cfn-guard、cdk-nag、taskcat、validate-template、Policy as Code | 安全团队要求在合并请求阶段拦截公开的 S3 桶与未加密的 EBS 卷，而不是等部署后再补救。 | 题干出现部署前静态扫描、模板语法校验、策略拦截选 cfn-lint 或 Checkov；问部署前拦截公开桶选 Checkov 或 cfn-nag；问 CDK 项目如何在合成阶段拦截不合规选 cdk-nag。 | cfn-lint 偏语法与规范，Checkov 与 cfn-nag 偏安全合规，cfn-guard 偏自定义策略断言。 | 中 |  | 未开始 |  |
| Domain 2：配置管理与基础设施即代码 | 17% | IaC 测试 | CloudFormation Hooks 与主动控制 | CloudFormation Hooks and Proactive Controls | 资源级钩子、栈级与变更集钩子、Guard 钩子、Lambda 钩子、失败与警告模式、Control Tower 主动控制 | CloudFormation Hooks 在资源创建、更新或删除之前检查配置，发现不合规时直接让操作失败或给出警告，把合规检查从部署后检测前移到部署时拦截。Control Tower 的主动控制就是基于 Hooks 实现的，可在全组织统一启用。 | Hook 可作用于单个资源、整个栈模板、变更集与 Cloud Control API 操作。托管 Guard 钩子直接引用存放在 S3 中的 Guard 规则，Lambda 钩子调用自定义函数返回通过或失败，也可开发自定义钩子注册到注册表。失败模式设为 FAIL 时阻断操作，设为 WARN 时只记录警告。与流水线中的 cfn-guard 扫描相比，Hooks 在服务端强制执行，绕过流水线直接部署同样会被拦截。Config 规则只能在资源存在后检测，Hooks 属于预防性控制。 | CloudFormation Hooks、Hook Target、RESOURCE、STACK、CHANGE_SET、CLOUD_CONTROL、Guard Hook、Lambda Hook、FailureMode、FAIL、WARN、Proactive Control | 平台团队要求任何人通过 CloudFormation 创建未加密的 RDS 实例都必须在部署时被直接拒绝，而不是事后告警。 | 题干出现部署时拦截不合规资源、不论是否经过流水线都要生效选 CloudFormation Hooks 或 Control Tower 主动控制；只在流水线中扫描模板选 cfn-guard；资源已存在后检测选 Config 规则；在 API 层面禁止某类动作选 SCP。 | Hooks 只拦截经 CloudFormation 或 Cloud Control API 发起的变更，控制台直接创建的资源要靠 SCP 或 Config 兜底。 | 中 | 栈级与变更集级目标、托管 Guard 钩子与 Lambda 钩子是 2024 年底推出的能力，较早资料只介绍资源级 Hooks。 | 未开始 | 【2026-12-28 练习复盘｜有错/薄弱】已答 1 错 1 正确率 0.0%；未答 2。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 2：配置管理与基础设施即代码 | 17% | 自助交付 | Service Catalog 自助交付 | AWS Service Catalog | 产品组合、产品与版本、启动约束、模板约束、通知约束、标签选项、跨账户共享、预置产品 | AWS Service Catalog 让平台团队把经过审批的 CloudFormation 或 Terraform 模板发布为产品，放进产品组合并授权给用户自助启动。用户无需拥有底层资源的创建权限，也能按标准配置交付环境，兼顾自助效率与治理合规。 | 管理员创建产品组合并添加产品与版本，再把组合授权给 IAM 用户、组或角色。启动约束指定一个 IAM 角色，由 Service Catalog 代为创建资源，最终用户只需 Service Catalog 权限；模板约束限制参数可选值；通知约束把栈事件发到 SNS；标签选项统一强制打标签。产品组合可共享给其他账户或整个组织，接收方导入后可叠加本地约束。Control Tower 的账户工厂本身就是一个 Service Catalog 产品。 | Portfolio、Product、Provisioning Artifact、Provisioned Product、Launch Constraint、Template Constraint、Notification Constraint、TagOptions、Portfolio Sharing、AppRegistry | 开发团队需要随时自助创建测试数据库，但公司规定只能用指定实例类型且必须加密，开发人员也不能拥有 RDS 管理权限。 | 题干出现自助申请标准化资源、用户没有底层权限、限制可选参数选 Service Catalog；用户因权限不足启动失败，答案是配置启动约束角色；出现组织内共享标准产品选产品组合共享；限制实例类型选模板约束。 | Service Catalog 面向最终用户自助交付并控制参数，StackSets 面向管理员批量下发基线，两者可以结合使用。 | 中 |  | 未开始 | 【2026-12-28 练习复盘｜有错/薄弱】已答 1 错 1 正确率 0.0%；未答 1。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 2：配置管理与基础设施即代码 | 17% | 多账户治理 | Organizations 与 Control Tower 账户工厂 | AWS Organizations and Control Tower Account Factory | 组织单元、落地区、日志归档与审计账户、账户工厂、AFT、CfCT、预防性检测性与主动控制、生命周期事件 | Organizations 提供多账户的层级结构、整合账单与组织策略；Control Tower 在其上自动搭建落地区，预置日志归档与审计账户、组织单元与控制，并通过账户工厂按标准模板批量创建与入驻新账户，实现多账户环境的标准化开户与持续治理。 | 落地区包含管理账户、安全组织单元下的日志归档与审计账户，并集成 IAM Identity Center。控制分预防性、检测性与主动三类，分别由 SCP 等组织策略、Config 规则与 CloudFormation Hooks 实现。账户工厂通过 Service Catalog 创建账户；AFT 用 Terraform 与 GitOps 流水线批量开户并执行定制；CfCT 用清单把 CloudFormation 模板与 SCP 随开户自动下发。账户创建会产生生命周期事件，可由 EventBridge 触发后续自动化。手工改动受管资源会造成落地区漂移。 | AWS Organizations、Organizational Unit、Landing Zone、Log Archive Account、Audit Account、Account Factory、Account Factory for Terraform、Customizations for Control Tower、Preventive Control、Detective Control、Proactive Control、CreateManagedAccount、Landing Zone Drift | 企业每月新建数十个业务账户，要求开户后自动接入集中日志、启用安全基线并部署组织统一的网络模板。 | 题干出现多账户标准化开户、自动入驻基线选 Control Tower 账户工厂；出现用 Terraform 批量开户选 AFT；出现账户创建后自动部署自定义模板与 SCP 选 CfCT 或监听生命周期事件；出现禁止成员账户关闭 CloudTrail 选预防性控制。 | Organizations 只提供账户结构与策略能力，Control Tower 在其上编排落地区、控制与开户流程；SCP 只限制权限不授予权限。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜有错/薄弱】已答 4 错 2 正确率 50.0%；未答 6。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |

## 03_弹性云方案

| 考试领域 | 领域权重 | 知识模块 | AWS 服务/技术 | 英文名称 | L4 子功能/组件 | 功能说明 | L5 技术原理/关键知识 | 关键配置/术语 | 典型业务场景 | DOP-C02 考试判断点 | 易混淆概念/区别 | 学习优先级 | 范围/版本备注 | 学习状态 | 个人笔记 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Domain 3：弹性云方案 | 15% | 多可用区与多区域 | 多可用区与多区域架构 | Multi-AZ and Multi-Region Architecture | 可用区隔离、负载均衡跨区、数据复制、DNS 路由、故障转移策略 | 多可用区把资源分散到同一区域内物理隔离的机房，单可用区故障时由负载均衡与多可用区部署承接流量；多区域则跨地理区域复制数据与部署应用，应对区域级灾难并降低访问延迟。 | 多可用区设计要点是每个子网只放一个可用区、负载均衡跨可用区注册目标、Auto Scaling 组覆盖多个子网、数据库用多可用区或 Aurora 多副本。多区域要解决数据复制、流量路由与一致性：Route 53 用故障转移、加权或延迟路由，DynamoDB 全局表与 Aurora 全局数据库提供跨区域复制，S3 用跨区域复制。跨区域还要考虑数据主权与延迟。 | Availability Zone、Multi-AZ、Route 53 Failover、Weighted Routing、Latency Routing、Cross-Region Replication、Global Database、Global Tables | 核心交易系统要求单机房故障不影响服务，同时在大区故障时能在一小时内切换到备用区域。 | 题干出现单机房故障、跨可用区容灾选多可用区；出现区域级灾难、跨地理区域切换选多区域；路由题先看健康检查与故障转移策略，再确认数据复制方向。 | 多可用区解决机房级故障，多区域解决区域级灾难，成本与数据一致性复杂度依次上升。 | 高 |  | 未开始 |  |
| Domain 3：弹性云方案 | 15% | 多可用区与多区域 | Route 53 路由策略与区域切换 | Route 53 Routing Policies and Application Recovery Controller | 简单、加权、延迟、故障转移、地理位置、地理邻近、多值应答、别名记录、评估目标健康、可用区转移、路由控制 | Route 53 通过多种路由策略决定 DNS 返回哪个端点，用于多区域流量分配、就近访问与灾难切换；Application Recovery Controller 进一步提供可控的区域切换开关与可用区转移，让故障切换由明确的操作或自动机制触发，而不只依赖健康检查。 | 加权按比例分流，延迟按最低网络延迟选区域，地理位置按用户所在地返回端点，多值应答返回多个健康地址，故障转移按主备健康状态返回。别名记录指向负载均衡、CloudFront 等资源，可开启评估目标健康。ARC 的可用区转移可临时把负载均衡流量移出故障可用区，路由控制以开关形式切换区域，依赖数据平面而非控制平面，更适合灾难时刻。 | Weighted Routing、Latency Routing、Failover Routing、Geolocation、Geoproximity、Multivalue Answer、Alias Record、Evaluate Target Health、Route 53 ARC、Zonal Shift、Zonal Autoshift、Routing Control | 双区域部署的交易系统平时按就近访问，主区域故障时由值班人员一键把全部流量切到备用区域。 | 题干出现按比例分流选加权；出现就近最低延迟选延迟路由；出现按国家返回不同内容选地理位置；出现主备切换选故障转移；出现可控的一键切区、避免依赖控制平面选 ARC 路由控制；出现单个可用区异常需临时撤流选可用区转移。 | 地理位置按用户位置匹配规则，延迟路由按实测网络延迟，两者结果可能不同；别名记录可用于区域顶点，CNAME 不能。 | 高 |  | 未开始 |  |
| Domain 3：弹性云方案 | 15% | 负载均衡 | 负载均衡跨区与后端故障恢复 | ELB Cross-Zone Load Balancing and Backend Recovery | 跨可用区负载均衡、目标组健康检查、注销延迟、慢启动、5xx 错误码、Auto Scaling 健康检查类型、可用区转移 | 负载均衡器把流量分发到多个可用区的健康目标，是实现可用区级容错与后端故障自动恢复的核心组件。正确配置跨可用区负载均衡、健康检查、注销延迟与 Auto Scaling 健康检查类型，才能在后端实例故障时自动摘除并补充容量。 | ALB 在负载均衡器级别始终开启跨可用区分发，可在目标组级别关闭；NLB 默认关闭。未开启时各可用区目标数不均会导致负载倾斜。失败达阈值的目标被摘除；注销延迟让在途请求完成再移除，慢启动让新目标逐步加载。502 多为目标返回无效响应，503 多为没有健康目标，504 多为目标处理超时。Auto Scaling 组改用负载均衡健康检查类型后，应用不健康的实例会被替换。 | Cross-Zone Load Balancing、Target Group、Health Check、HealthyThresholdCount、UnhealthyThresholdCount、Deregistration Delay、Slow Start、HTTP 502、HTTP 503、HTTP 504、ELB Health Check Type、Zonal Shift | 两个可用区的实例数量不同，开启健康检查后仍有部分实例过载，同时偶发 504 错误。 | 题干出现可用区之间负载不均选开启跨可用区负载均衡；出现应用已挂但实例未被替换，改用负载均衡健康检查类型；出现发布时在途连接被中断调整注销延迟；出现 503 先查目标组是否还有健康目标，504 先查后端处理耗时与超时设置。 | 负载均衡健康检查只负责摘除目标，替换实例要靠 Auto Scaling；跨可用区负载均衡解决分布不均，不解决整个可用区故障。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜高频错误】已答 4 错 3 正确率 25.0%；未答 1。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 3：弹性云方案 | 15% | 计算弹性 | EC2 Auto Scaling | EC2 Auto Scaling | 启动模板、目标跟踪、步进与计划策略、冷却期、生命周期钩子、实例刷新 | EC2 Auto Scaling 按启动模板创建实例，依据目标跟踪、步进、简单或计划策略调整容量，并通过健康检查替换不健康实例，在流量波动中维持应用可用性、性能与成本平衡，减少人工干预。 | 启动模板支持混合实例策略，可组合按需与 Spot、多实例类型与多可用区。目标跟踪策略围绕一个指标维持目标值，如平均 CPU 百分之五十；步进策略按阈值区间分档扩缩；计划策略按时间预设容量；预测策略基于历史负载。冷却期与实例预热避免震荡，生命周期钩子在实例启动或终止时执行自定义动作，实例刷新用于滚动替换到新启动模板。 | Launch Template、Target Tracking、Step Scaling、Scheduled Scaling、Predictive Scaling、Cooldown、Warm-up、Lifecycle Hook、Instance Refresh、Mixed Instances Policy | 白天流量高峰需要自动扩容，夜间缩到最小容量，同时用 Spot 降低三成计算成本。 | 题干出现按指标维持目标值选目标跟踪；出现按时间段预设容量选计划策略；不扩容先查最大容量、冷却期、子网 IP 容量与负载均衡健康检查。 | 目标跟踪关注指标目标值，步进策略关注阈值区间，计划策略只按时间不按负载。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜低覆盖预警】已答 2/5，未答 3，正确率 100.0%。建议补做剩余题并验证。 |
| Domain 3：弹性云方案 | 15% | 计算弹性 | Application Auto Scaling 与 Lambda 并发 | Application Auto Scaling and Lambda Concurrency | 可扩缩目标、目标跟踪策略、预留并发、预置并发、账户配额 | Application Auto Scaling 把扩缩能力扩展到 ECS 服务、DynamoDB 表、Aurora 只读副本、Spot Fleet 与 Lambda 预置并发等目标；Lambda 并发则分预留并发与预置并发，控制函数可用的执行槽位，两者都通过指标驱动容量调整，避免过配或欠配。 | Application Auto Scaling 通过注册可扩缩目标再配置目标跟踪或步进策略，可设置最小、最大容量与冷却时间。Lambda 预留并发从账户共享池中划出，既保证该函数额度又限制其上限；预置并发提前初始化执行环境，消除冷启动，可按计划或跟踪利用率自动调整。账户默认并发配额有限，突发流量会触发请求过多异常。 | Scalable Target、RegisterScalableTarget、PutScalingPolicy、Reserved Concurrency、Provisioned Concurrency、Cold Start、TooManyRequestsException、Unreserved Pool | 在线推理函数延迟敏感，需要在早晚高峰前预热执行环境，同时防止单个函数耗尽账户并发。 | 题干出现消除冷启动、提前初始化选预置并发；出现限制某函数最大并发、保护其他函数选预留并发；限流报错先查账户配额与预留并发设置。 | 预留并发是额度划分与上限，预置并发是提前初始化的环境数量，两者可同时使用。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜有错/薄弱】已答 1 错 1 正确率 0.0%；未答 6。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 3：弹性云方案 | 15% | 容器弹性 | ECS 与 EKS 容器弹性 | Container Elasticity on ECS and EKS | 服务自动扩缩、容量提供者、HPA、Cluster Autoscaler、Karpenter、节点整合 | 容器弹性分两层：服务层按请求或资源指标增减任务或 Pod 数量，集群层增减节点或按需拉起节点。ECS 用 Service Auto Scaling 与容量提供者，EKS 用 HPA、Cluster Autoscaler 或 Karpenter，两层要协同否则会出现 Pod 待调度或节点空闲。 | ECS 服务自动扩缩以 CPU、内存或负载均衡每目标请求数为目标，配合部署配置的最小健康百分比与最大百分比保证发布期间容量。ECS 容量提供者支持托管扩缩，按任务需求调整底层 Auto Scaling 组。EKS 的 HPA 依据 metrics-server 的 CPU、内存或自定义指标调整副本数，Cluster Autoscaler 调整节点组，Karpenter 直接按 Pod 需求选择实例类型并支持整合与 Spot。 | Service Auto Scaling、Capacity Provider、ALBRequestCountPerTarget、HPA、Cluster Autoscaler、Karpenter、metrics-server、Consolidation | 电商大促时 ECS 服务要随请求数扩容，EKS 集群要快速补充 Spot 节点并合并空闲节点降低成本。 | 题干出现按负载均衡请求数扩任务选 ECS 服务自动扩缩；出现按 Pod 指标扩副本选 HPA；出现按 Pod 需求直接选实例、快速扩节点选 Karpenter；节点扩容滞后先查节点组上限与子网容量。 | HPA 扩 Pod 副本，Cluster Autoscaler 与 Karpenter 扩节点，二者层级不同但需配合。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜有错/薄弱】已答 2 错 2 正确率 0.0%；未答 5。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 3：弹性云方案 | 15% | 无服务器弹性 | 无服务器弹性与异步调用 | Serverless Elasticity and Async Invocation | 事件源映射、批量拉取、部分批处理失败、异步重试、入口限流、按需容量 | 无服务器架构把扩缩交给平台：Lambda 按请求自动伸缩，API Gateway 做入口限流，DynamoDB 按需容量自动吞吐，异步调用通过事件源映射批量拉取并重试，整体无需预置服务器。 | Lambda 同步调用受函数并发与下游限制，异步调用默认重试两次后进入死信队列或目标。SQS 事件源映射可设批量大小与最大批处理窗口，开启部分批处理响应后只重试失败消息。API Gateway 有限流与突发配额，可配使用计划与 API 密钥。DynamoDB 按需模式随流量自动扩缩，预置模式需配合 Application Auto Scaling。Step Functions 用于长流程编排。 | Event Source Mapping、Batch Size、Maximum Batching Window、ReportBatchItemFailures、Async Retry、DLQ、On-Demand Capacity、Usage Plan、Step Functions | 图片上传后触发异步处理，流量突增时不能丢消息，单条失败不能导致整批重试。 | 题干出现异步处理、批量拉取、只重试失败消息选事件源映射加部分批处理响应；出现入口限流、API 密钥配额选 API Gateway 使用计划；长流程选 Step Functions。 | 同步调用由调用方重试，异步调用由 Lambda 服务重试并进入死信队列，重试语义不同。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜高频错误】已答 3 错 2 正确率 33.3%；未答 2。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 3：弹性云方案 | 15% | 解耦与背压 | SQS 与 SNS 队列背压 | SQS and SNS Backpressure | 标准与 FIFO 队列、可见性超时、死信队列、长轮询、发布订阅扇出 | 队列用于解耦生产者与消费者，把突发流量缓冲为可处理的积压。SQS 提供标准与 FIFO 两种队列，SNS 提供发布订阅扇出，消费者按自身吞吐拉取，从而形成背压保护下游。 | 标准队列至少一次投递、尽力排序、几乎无限吞吐；FIFO 队列用消息组 ID 保证组内顺序、用去重 ID 保证恰好一次处理，吞吐受批次影响。可见性超时内消息不被重复消费，超时未删除会重新可见；最大接收次数控制重投，超过后进入死信队列。长轮询最长二十秒可降低空轮询成本。消息默认保留四天、最长十四天，单条上限已于 2025 年 8 月由 256 KiB 提升到 1 MiB，更大载荷仍用扩展客户端库把正文放到 S3。 | Standard Queue、FIFO Queue、MessageGroupId、DeduplicationId、Visibility Timeout、MaxReceiveCount、DLQ、Long Polling、SNS Fanout | 订单写入后要同时触发库存、通知与审计三个下游，且下游故障时不能阻塞下单主流程。 | 题干出现解耦、削峰、失败重试后进死信选 SQS；出现一对多广播、按属性过滤选 SNS；出现严格顺序选 FIFO 加消息组；重复消费先查可见性超时。 | SQS 是拉取式点对点队列，SNS 是推送式发布订阅，EventBridge 是事件路由总线。 | 高 | 单条消息上限于 2025 年 8 月由 256 KiB 提升到 1 MiB，较早的题目与资料仍按 256 KB 描述。 | 未开始 |  |
| Domain 3：弹性云方案 | 15% | 缓存与加速 | 缓存与 CDN 加速 | Caching and CDN | 缓存模式、TTL、缓存键、边缘缓存、源站保护、签名访问 | 缓存把热点数据放在更近或更快的位置，减少数据库与源站压力。ElastiCache 提供内存缓存，CloudFront 提供边缘内容分发，Global Accelerator 优化网络路径但不缓存内容，适合长连接与固定入口。 | 常见缓存模式为旁路缓存：先查缓存，未命中再查数据库并回填；写操作可先更新数据库再删除缓存。要设置 TTL 与随机抖动避免同时失效造成击穿，用互斥锁或单飞机制防止缓存重建风暴。CloudFront 按 TTL 与缓存键缓存响应，支持源站保护、无效化与签名 URL；静态资源用长 TTL 加版本化文件名，动态内容用短 TTL 或禁用缓存。 | Cache-Aside、TTL、Cache Key、Thundering Herd、ElastiCache、CloudFront、Origin Shield、Invalidation、Signed URL、Global Accelerator | 商品详情页读多写少，数据库压力大，需要把热点商品缓存到内存并让静态图片走边缘节点。 | 题干出现读多写少、降低数据库压力选 ElastiCache；出现全球静态内容加速、边缘缓存选 CloudFront；出现固定 IP、TCP 加速且不缓存选 Global Accelerator；缓存击穿先查 TTL 抖动与互斥重建。 | CloudFront 缓存 HTTP 内容，Global Accelerator 只优化网络路径，ElastiCache 缓存应用数据。 | 中 |  | 未开始 | 【2026-12-28 练习复盘｜低覆盖预警】已答 2/6，未答 4，正确率 100.0%。建议补做剩余题并验证。 |
| Domain 3：弹性云方案 | 15% | 缓存与加速 | CloudFront 源组故障转移 | CloudFront Origin Failover | 源组、主源与备源、故障转移状态码、连接尝试与超时、源访问控制、多区域 S3 源 | CloudFront 源组由一个主源和一个备源组成，当主源返回指定错误码或连接超时时，CloudFront 自动把该请求改发到备源，用于在区域级源站故障时保持静态内容与读请求可用，无需修改 DNS 或客户端配置。 | 故障转移条件可选 500、502、503、504、403、404 等状态码，连接尝试次数与连接超时决定多久判定主源不可达。源组只对 GET、HEAD 与 OPTIONS 请求做故障转移，写请求不会切换，因此适合静态站点与读多写少的场景。典型组合是两个区域的 S3 桶通过跨区域复制保持内容一致，再分别作为主备源，并用源访问控制限制桶只允许 CloudFront 读取。CloudFront 本身是全球服务，不需要再做区域级切换。 | Origin Group、Primary Origin、Secondary Origin、Failover Criteria、Connection Attempts、Connection Timeout、Origin Access Control、S3 Cross-Region Replication、Origin Shield | 全球静态站点的主区域 S3 出现故障，要求用户访问不受影响，且不能等待 DNS 缓存过期。 | 题干出现静态内容源站区域故障自动切换、无需改 DNS 选 CloudFront 源组；出现写请求也要切换则源组不适用，应考虑 Route 53 或应用层方案；源站桶要配合跨区域复制保持一致；限制桶只允许 CloudFront 访问选源访问控制。 | 源组按单个请求即时切换，Route 53 故障转移按健康检查切换 DNS 应答，并受客户端缓存时间影响。 | 中 |  | 未开始 |  |
| Domain 3：弹性云方案 | 15% | 数据层弹性 | Aurora 与 DynamoDB 数据层弹性 | Data Tier Resilience | 多副本存储、自动故障转移、跨区域复制、全局表、时间点恢复、备份保管库 | 数据层弹性依赖多副本、自动故障转移与跨区域复制。Aurora 用共享存储多副本与只读副本扩展读能力，DynamoDB 用多可用区复制与全局表实现跨区域多活，备份与时间点恢复兜底。 | Aurora 存储跨三个可用区六副本，主实例故障时自动提升只读副本；Aurora 全局数据库跨区域复制延迟通常在一秒内，可做灾难恢复或低延迟读。DynamoDB 分区自动扩展，全局表在多区域间双向复制，冲突按最后写入者获胜。RDS 多可用区是同步备用用于故障转移，读副本是异步复制用于扩展读。AWS Backup 可跨区域复制备份并用保管库锁防篡改。 | Aurora Replica、Aurora Global Database、RDS Multi-AZ、Read Replica、DynamoDB Global Tables、Point-in-Time Recovery、AWS Backup、Vault Lock | 订单库要求区域故障时数据丢失不超过一秒，且读流量能就近访问。 | 题干出现关系库跨区域容灾、低复制延迟选 Aurora 全局数据库；出现键值库多区域多活选 DynamoDB 全局表；出现同步备用自动故障转移选 RDS 多可用区。 | 多可用区的备用实例不承接读流量，读副本承接读但通常不自动故障转移，Aurora 副本可以。 | 高 |  | 未开始 |  |
| Domain 3：弹性云方案 | 15% | 数据层弹性 | 数据库故障转移与切换演练 | Database Failover and Switchover Testing | RDS 多可用区带故障转移重启、Aurora 副本优先级、全局数据库切换与故障转移、跨区域只读副本提升、端点与 DNS | 数据库是多可用区与多区域方案中最难切换的一层，需要提前设计并演练故障转移流程。RDS、Aurora 与全局数据库各有不同的切换方式与数据丢失风险，演练要验证 RTO 与 RPO 是否达标，以及应用能否通过端点自动重连。 | RDS 多可用区可用带故障转移的重启来演练，切换后端点 DNS 指向新主库，应用需处理重连与 DNS 缓存。Aurora 按副本优先级层级选择提升对象，可用 failover-db-cluster 演练。Aurora 全局数据库的切换用于计划内迁移主区域，先同步数据，不丢数据；故障转移用于主区域不可用，可能丢失未复制的数据。RDS 跨区域只读副本提升后成为独立实例，复制中断，切回需重建复制。 | Reboot with Failover、Promotion Tier、failover-db-cluster、Cluster Endpoint、Global Database Switchover、Global Database Failover、Detach and Promote、Cross-Region Read Replica、Promote Read Replica、AWS FIS | 监管要求每季度证明订单库能在区域故障时切到备用区域，并量化实际数据丢失量与恢复时长。 | 题干出现演练多可用区切换选带故障转移重启；出现计划内迁移主区域且不丢数据选全局数据库切换；出现主区域宕机选全局数据库故障转移并评估数据丢失；出现只读副本提升后无法回切，答案是重建复制；应用写死实例地址是常见错因。 | 切换是计划内操作、零数据丢失；故障转移是计划外操作、可能丢数据；只读副本提升是单向操作，不会自动回切。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜有错/薄弱】已答 1 错 1 正确率 0.0%；未答 5。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 3：弹性云方案 | 15% | 数据层弹性 | S3 跨区域复制与多区域接入点 | S3 Replication and Multi-Region Access Points | 跨区域复制、同区域复制、复制时间控制、批量复制、删除标记复制、KMS 加密对象复制、多区域接入点故障转移控制 | S3 复制把对象异步复制到另一个桶，跨区域复制用于灾难恢复、合规与就近访问，同区域复制用于日志汇聚与账户隔离；多区域接入点提供一个全局端点，把请求路由到多个区域的桶，并可在故障时切换主备区域。 | 复制要求源桶与目标桶都开启版本控制，并为复制配置 IAM 角色；可跨账户并改写副本所有权。新规则默认只复制之后写入的对象，存量对象用批量复制。删除标记可选择复制，指定版本的删除不会复制。KMS 加密对象需在规则中显式启用并授权目标密钥。复制时间控制提供有 SLA 的复制时效。多区域接入点可设主动与被动路由。 | Cross-Region Replication、Same-Region Replication、Versioning、Replication Rule、S3 Batch Replication、Delete Marker Replication、Replication Time Control、Replica Ownership、Multi-Region Access Point、Failover Controls | 关键文档桶需要在另一区域保存实时副本，历史存量对象也要一并复制，且副本归属灾备账户。 | 题干出现跨区域保存副本选跨区域复制并先开版本控制；出现存量对象没复制选批量复制；出现需要可预测复制时效选复制时间控制；出现删除没同步先查删除标记复制；出现单一全局端点与区域故障切换选多区域接入点。 | 复制是异步副本不是备份，误删或覆盖也会被同步过去，防误删要靠版本控制、对象锁或 AWS Backup。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜高频错误】已答 7 错 6 正确率 14.3%；未答 0。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 3：弹性云方案 | 15% | 备份与灾备 | AWS Backup 跨区域跨账户备份 | AWS Backup Cross-Region and Cross-Account | 备份计划、备份规则、备份保管库、跨区域复制、跨账户复制、保管库锁、组织备份策略、恢复测试 | AWS Backup 用统一的备份计划集中管理 EC2、EBS、RDS、Aurora、DynamoDB、EFS、S3 等资源的备份，支持把恢复点复制到其他区域与其他账户，并用保管库锁防止删除，满足灾备恢复点目标与合规留存要求。 | 备份计划由规则组成，规则定义频率、备份窗口、生命周期与复制动作，资源按标签或资源 ID 纳入计划。恢复点存放在保管库中，保管库有独立的访问策略与 KMS 密钥；跨账户复制需在 Organizations 中启用，并让目标保管库授权来源账户。保管库锁的合规模式在冷静期结束后连管理员也无法删除恢复点或缩短保留期。恢复测试可定期自动还原验证。 | Backup Plan、Backup Rule、Backup Vault、Recovery Point、Copy Action、Cross-Account Backup、Vault Lock、Governance Mode、Compliance Mode、Backup Policy、Restore Testing、Backup Audit Manager | 勒索软件防护要求所有生产数据库备份每天复制到独立灾备账户的另一区域，且任何人都无法提前删除。 | 题干出现集中管理多服务备份、按标签纳管选 AWS Backup；出现复制到另一区域或账户选复制动作；出现防删除、满足监管留存选合规模式保管库锁；出现定期验证可恢复选恢复测试；跨账户复制失败先查组织设置与目标保管库策略。 | 备份提供时间点恢复能力，S3 复制与全局表提供实时副本但会同步误删，两者互补而不能互相替代。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜高频错误】已答 3 错 2 正确率 33.3%；未答 1。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 3：弹性云方案 | 15% | 备份与灾备 | Elastic Disaster Recovery 灾备复制 | AWS Elastic Disaster Recovery | 复制代理、暂存区子网、持续块级复制、时间点恢复、演练启动、恢复实例、故障回切 | AWS Elastic Disaster Recovery 把本地、其他云或其他 AWS 区域的服务器持续复制到 AWS 的低成本暂存区，平时只保留复制数据与轻量复制服务器，灾难时按启动设置快速拉起恢复实例，以较低成本获得接近热备的恢复能力。 | 源服务器安装复制代理后做持续块级复制，数据写入暂存区子网的复制服务器与低成本 EBS 卷。恢复时按启动模板启动恢复实例，可选最新状态或某个时间点，用于应对勒索软件等数据损坏。演练模式可在不中断复制的情况下启动演练实例。故障解除后可回切到原环境。官方定位为秒级 RPO 与分钟级 RTO，但应用层一致性仍需自行验证。 | AWS Elastic Disaster Recovery、AWS Replication Agent、Staging Area Subnet、Replication Server、Continuous Block-Level Replication、Point-in-Time Recovery、Drill、Recovery Instance、Launch Template、Failback | 本地机房的数十台业务服务器需要以较低成本在 AWS 建立灾备，要求分钟级恢复并能定期无中断演练。 | 题干出现本地或跨区域服务器整机灾备、持续块级复制、低成本暂存区选 Elastic Disaster Recovery；出现恢复到勒索发生前的时间点选时间点恢复；出现不影响生产的演练选演练启动；只需定时备份与还原选 AWS Backup。 | Elastic Disaster Recovery 持续复制整台服务器并能快速拉起，AWS Backup 做时间点备份还原，前者 RTO 更短但持续复制成本更高。 | 中 | 基于 CloudEndure Disaster Recovery 技术构建，旧资料中的 CloudEndure 灾备即指同类能力。 | 未开始 |  |
| Domain 3：弹性云方案 | 15% | 故障隔离 | 故障隔离与混沌工程 | Fault Isolation and Chaos Engineering | 舱壁、限流、熔断、超时重试、故障注入、停止条件、演练 | 故障隔离通过舱壁、限流、超时与熔断把故障限制在局部，避免级联雪崩；混沌工程主动注入故障验证假设，AWS Fault Injection Service 提供受控实验，在真实环境中验证弹性设计。 | 舱壁可按单元或分片拆分资源池，单池故障不影响其他池；限流在入口丢弃超额请求，熔断在依赖持续失败时快速失败并半开探测；超时与重试要配指数退避与抖动，避免重试风暴。故障注入实验由动作、目标与停止条件组成，可停止实例、杀死 ECS 任务、注入网络延迟或触发数据库故障转移，停止条件绑定 CloudWatch 告警，越界自动终止实验。 | Bulkhead、Cell-Based Architecture、Rate Limiting、Circuit Breaker、Exponential Backoff、Jitter、AWS FIS、Stop Condition、Game Day | 团队想验证单个可用区失效时服务是否仍满足延迟目标，又不希望实验失控影响全站。 | 题干出现主动注入故障、验证弹性假设、实验自动停止选故障注入服务；出现隔离资源池、防止级联失败选舱壁与熔断；重试风暴要加退避与抖动。 | 混沌工程是主动验证，故障隔离是被动防护；故障注入不是压测，重点是注入特定故障。 | 中 |  | 未开始 | 【2026-12-28 练习复盘｜未覆盖新考点】本次未作答 1 题（几乎全未覆盖，已答题中未出现）：375。见 14_未覆盖新考点 / 15_新考点专项题。 |

## 04_监控与日志

| 考试领域 | 领域权重 | 知识模块 | AWS 服务/技术 | 英文名称 | L4 子功能/组件 | 功能说明 | L5 技术原理/关键知识 | 关键配置/术语 | 典型业务场景 | DOP-C02 考试判断点 | 易混淆概念/区别 | 学习优先级 | 范围/版本备注 | 学习状态 | 个人笔记 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Domain 4：监控与日志 | 15% | 指标与告警 | CloudWatch 指标与维度 | CloudWatch Metrics and Dimensions | 命名空间、维度、统计值、分辨率、指标数学、数据保留 | CloudWatch 指标是带时间戳与维度的数值序列，AWS 服务自动发布基础指标，自定义指标由应用或代理上报，维度和统计方式决定告警与图表能否正确聚合与展示。 | 指标由命名空间、指标名、维度与时间戳唯一确定，单指标最多三十个维度。基础监控粒度五分钟，详细监控一分钟，自定义指标可高至一秒。统计值包括平均值、总和、最小值、最大值、样本数与百分位。数据保留随时间粒度变化：一分钟数据保留十五天，五分钟数据保留六十三天，一小时数据保留四百五十五天。高基数维度会显著增加费用。 | Namespace、Dimension、Statistic、Percentile、Detailed Monitoring、High-Resolution、Metric Math、Retention、Embedded Metric Format | 需要按环境、服务、实例三个维度切片查看延迟，并对高基数标签带来的成本做评估。 | 题干出现指标聚合、维度切片、自定义指标上报选 CloudWatch 指标；告警不触发先查维度是否匹配、统计周期与数据点数量，再查指标是否按时上报。 | 维度是指标的标识而不是标签集合，维度不同就是不同指标，不能直接跨维度求和。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜有错/薄弱】已答 1 错 1 正确率 0.0%；未答 0。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 4：监控与日志 | 15% | 指标与告警 | CloudWatch 告警与复合告警 | CloudWatch Alarms and Composite Alarms | 告警状态、评估周期、数据点判定、缺失数据处理、告警动作、复合条件 | CloudWatch 告警监控单个指标或指标数学表达式，达到阈值后切换状态并触发 SNS、Auto Scaling 或 SSM 动作；复合告警把多个告警用与、或、非组合，降低噪声并表达更贴近业务的组合条件。 | 告警状态为正常、告警与数据不足。评估配置包括周期、评估周期数与触发所需数据点数，实现多取一判定；缺失数据处理可取视为越界、视为正常、忽略或缺失。复合告警只引用其他告警，不直接引用指标，可减少告警风暴。告警动作分告警、恢复与数据不足三类，可同时通知 SNS 并触发 EC2 恢复或 Auto Scaling。 | Alarm State、EvaluationPeriods、DatapointsToAlarm、TreatMissingData、Composite Alarm、Alarm Action、Metric Math、Anomaly Detection | 磁盘使用率高但 CPU 正常时不应打扰值班，只有两者同时越界才升级为事故。 | 题干出现多个条件同时满足才告警、减少误报选复合告警；告警长期数据不足先查指标是否上报、维度与周期是否匹配，再看缺失数据处理设置。 | 复合告警组合的是告警状态，指标数学组合的是指标数值，前者用于降噪后者用于派生指标。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜有错/薄弱】已答 1 错 1 正确率 0.0%；未答 2。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 4：监控与日志 | 15% | 指标与告警 | CloudWatch 代理与自定义指标 | CloudWatch Agent and Custom Metrics | 统一代理、内存与磁盘指标、procstat、StatsD 与 collectd、Parameter Store 配置、PutMetricData、嵌入式指标格式 | EC2 默认只上报虚拟化层可见的 CPU、网络、磁盘读写等指标，内存使用率、磁盘空间与进程状态需要在实例内安装 CloudWatch 代理采集；应用自定义业务指标则可通过 PutMetricData 接口或嵌入式指标格式日志上报。 | 代理配置定义指标、日志与采集间隔，通常存放在以 AmazonCloudWatch 开头的 Parameter Store 参数中，再用 Systems Manager 批量安装代理并拉取配置，实例角色需附加代理服务器策略。代理可采集内存、磁盘、交换分区与进程指标，接收 StatsD 与 collectd 数据，并附加 Auto Scaling 组名等维度。嵌入式指标格式把指标写进结构化 JSON 日志，由 CloudWatch Logs 异步提取，适合 Lambda 高并发场景；PutMetricData 适合低频上报，受接口配额限制。 | CloudWatch Agent、amazon-cloudwatch-agent.json、AmazonCloudWatch- Parameter、CloudWatchAgentServerPolicy、mem_used_percent、disk_used_percent、procstat、StatsD、collectd、append_dimensions、PutMetricData、Embedded Metric Format | 运维需要对数百台 EC2 的内存与根分区使用率告警，并让 Lambda 函数上报每笔订单的处理耗时。 | 题干出现内存或磁盘空间指标没有数据选安装 CloudWatch 代理；出现批量下发代理配置选 Parameter Store 加 Systems Manager；出现 Lambda 高并发上报业务指标且不想同步调接口选嵌入式指标格式；代理没有数据先查实例角色与代理运行状态。 | 基础监控与详细监控只改变上报频率，不会新增内存指标；嵌入式指标格式走日志通道，PutMetricData 走指标接口。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜低覆盖预警】已答 1/4，未答 3，正确率 100.0%。建议补做剩余题并验证。 |
| Domain 4：监控与日志 | 15% | 指标与告警 | CloudWatch 异常检测 | CloudWatch Anomaly Detection | 异常检测模型、预期值带、标准差带宽、排除时段、上下界比较方式、日志异常检测 | CloudWatch 异常检测用机器学习模型学习指标的历史规律，包括每日与每周的周期和趋势，生成随时间变化的预期值区间；告警在指标越出区间时触发，适合有明显周期、难以设定固定阈值的指标。 | 启用异常检测后，模型基于历史数据训练并持续更新，生成预期值带，带宽由标准差倍数决定，倍数越大越不敏感。告警比较方式可选高于上界、低于下界或越出任一边界。发布、促销或已知故障时段可设为排除时段，避免污染模型。图表中用异常检测带函数展示区间。CloudWatch Logs 另有日志异常检测，可识别日志模式的异常变化。 | Anomaly Detection、ANOMALY_DETECTION_BAND、Standard Deviation、Band Width、GreaterThanUpperThreshold、LessThanLowerThreshold、LessThanLowerOrGreaterThanUpperThreshold、Excluded Time Periods、Log Anomaly Detection | 网站流量白天高夜间低，固定阈值告警要么夜间漏报要么白天误报，需要按时段自动调整阈值。 | 题干出现指标有日周周期、固定阈值误报多、需要自动学习基线选异常检测告警；出现只关心骤降选低于下界的比较方式；出现促销或发布期间数据会污染模型选排除时段；出现明确的硬性上限仍用静态阈值告警。 | 异常检测告警的阈值随时间变化，静态阈值告警固定不变；复合告警组合告警状态，可以把异常检测告警作为子告警。 | 中 |  | 未开始 | 【2026-12-28 练习复盘｜有错/薄弱】已答 2 错 2 正确率 0.0%；未答 0。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 4：监控与日志 | 15% | 指标与告警 | CloudWatch 指标流 | CloudWatch Metric Streams | 指标流、Firehose 投递、S3 与第三方目标、JSON 与 OpenTelemetry 格式、命名空间筛选、附加统计 | CloudWatch 指标流把指标以近实时方式持续推送到 Kinesis Data Firehose，再投递到 S3 数据湖或第三方监控平台，替代定时调用接口轮询拉取，适合把大量 AWS 指标统一送入外部可观测平台或做长期分析。 | 创建指标流时选择包含或排除的命名空间，输出格式可选 JSON 或 OpenTelemetry，目标是 Firehose 传输流，由其缓冲后写入 S3、HTTP 端点或合作伙伴平台，并可配置百分位等附加统计。指标流按推送的指标更新数计费，筛选范围决定成本。与轮询接口相比，指标流延迟更低，也不受接口调用配额限制。落入 S3 的数据可配合 Glue 与 Athena 做长期分析。原指标仍按原规则保留在 CloudWatch 中。 | Metric Stream、Kinesis Data Firehose、Include Filter、Exclude Filter、JSON Output Format、OpenTelemetry Format、Additional Statistics、HTTP Endpoint、Glue、Athena | 公司统一使用第三方可观测平台，需要把多个账户的 CloudWatch 指标近实时同步过去，而不是定时轮询接口。 | 题干出现指标近实时推送到第三方平台或 S3、避免轮询 GetMetricData 选指标流加 Firehose；出现日志实时转发选订阅过滤器而不是指标流；指标流费用过高时先收窄命名空间筛选范围。 | 指标流推送指标数据，订阅过滤器推送日志事件，导出任务批量导出历史日志，三者通道与时效不同。 | 中 | Kinesis Data Firehose 已于 2024 年更名为 Amazon Data Firehose，考纲与题目可能仍沿用旧名。 | 未开始 | 【2026-12-28 练习复盘｜未覆盖新考点】本次未作答 1 题（几乎全未覆盖，已答题中未出现）：341。见 14_未覆盖新考点 / 15_新考点专项题。 |
| Domain 4：监控与日志 | 15% | 日志 | CloudWatch Logs 与 Logs Insights | CloudWatch Logs and Logs Insights | 日志组与日志流、保留策略、指标过滤器、订阅过滤器、查询语法 | CloudWatch Logs 集中收集应用与系统日志，按日志组和日志流组织，支持保留策略、指标过滤、订阅转发；Logs Insights 用查询语言对日志做聚合、过滤与统计，无需先导出或自建检索集群。 | 日志组是同一类日志的容器，日志流是单个来源的序列。查询语法包含字段选择、过滤、解析、统计、排序与限制，可用通配与正则匹配，支持按时间分桶统计。指标过滤器把匹配到的日志计数或数值转成 CloudWatch 指标。订阅过滤器可把日志实时转发到 Lambda、Kinesis Data Streams 或 Firehose。日志加密用 KMS，跨账户订阅需配置目标与权限。 | Log Group、Log Stream、Retention、Metric Filter、Subscription Filter、Logs Insights、parse、stats、bin、Live Tail | 生产接口偶发超时，需要在几分钟内按状态码和耗时分布定位问题，而不是逐条翻日志。 | 题干出现日志聚合查询、按字段统计、快速排错选 Logs Insights；日志未出现在组里先查代理配置、权限与区域，再查订阅过滤是否把它转走。 | 指标过滤器生成指标用于告警，订阅过滤器转发原始日志，Logs Insights 只做查询不改变存储。 | 高 |  | 未开始 |  |
| Domain 4：监控与日志 | 15% | 日志 | 实时日志处理管道 | Real-Time Log Processing Pipeline | 订阅过滤器、Kinesis Data Streams、Data Firehose、Lambda 转换、OpenSearch、S3 事件通知、动态分区 | 实时日志管道把日志从产生端持续送到检索与分析系统：CloudWatch Logs 订阅过滤器把匹配日志推给 Kinesis、Firehose 或 Lambda，Firehose 负责缓冲、转换并投递到 S3、OpenSearch 等目标；落到 S3 的日志文件还可用事件通知触发后续处理。 | 订阅过滤器按过滤模式选择日志，目标可为 Kinesis Data Streams、Firehose、Lambda 或 OpenSearch，每个日志组最多两个订阅过滤器，也可使用账户级订阅策略。需要多个消费者并发处理或回放时选 Data Streams；只需托管投递时选 Firehose，它按缓冲大小与时间批量投递，可用 Lambda 转换记录、转为 Parquet、按字段动态分区，失败记录可备份到 S3。ALB 访问日志等落到 S3 后，可配置 S3 事件通知触发 Lambda 解析并写入 OpenSearch 或 CloudWatch Logs，再用 OpenSearch Dashboards 检索与可视化。 | Subscription Filter、Account-Level Subscription Policy、Kinesis Data Streams、Amazon Data Firehose、Buffering Hints、Data Transformation、Record Format Conversion、Dynamic Partitioning、S3 Event Notification、Amazon OpenSearch Service、OpenSearch Dashboards | 安全团队要在几秒到几分钟内检索所有应用日志与 ALB 访问日志中的异常请求，并按日期分区长期保存在 S3。 | 题干出现日志近实时检索与可视化选订阅过滤器加 Firehose 投递 OpenSearch；出现多个消费者、需要回放选 Kinesis Data Streams；出现零运维投递到 S3 并转列式格式选 Firehose；出现 S3 上的新日志文件自动处理选 S3 事件通知加 Lambda。 | Firehose 是近实时缓冲投递，不支持多消费者回放；Data Streams 保留数据供多个消费者读取，但需要自己编写消费程序。 | 高 | Kinesis Data Firehose 已于 2024 年更名为 Amazon Data Firehose。 | 未开始 | 【2026-12-28 练习复盘｜有错/薄弱】已答 4 错 2 正确率 50.0%；未答 1。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 4：监控与日志 | 15% | 日志 | 日志加密与敏感数据保护 | Log Encryption and Data Protection | 日志组 KMS 加密、密钥策略服务主体、数据保护策略、敏感数据掩码、解除掩码权限、日志采集权限、导出加密 | 日志常含凭证、个人信息等敏感数据，需要同时做到静态加密、传输加密与访问最小化。CloudWatch Logs 支持用客户托管 KMS 密钥加密日志组，并可通过数据保护策略自动识别并掩码敏感字段，只有获授权的人员才能查看原文。 | CloudWatch Logs 默认已做服务端加密；需要自管密钥时把 KMS 密钥关联到日志组，密钥策略必须允许所在区域的 CloudWatch Logs 服务主体使用，并可用加密上下文限定日志组。数据保护策略用托管数据标识符识别邮箱、信用卡号、凭证等，写入时即掩码，查看原文需要解除掩码权限。采集端角色需有写日志权限。导出到 S3 的日志用 SSE-KMS 加密并用桶策略强制 TLS。 | KMS Key Association、associate-kms-key、logs.region.amazonaws.com、Encryption Context、Data Protection Policy、Managed Data Identifier、Masking、logs:Unmask、logs:PutLogEvents、SSE-KMS、aws:SecureTransport | 审计发现应用日志中出现了用户信用卡号与访问令牌，要求日志仍可用于排错，但普通开发人员只能看到掩码后的内容。 | 题干出现日志中敏感数据自动掩码、限制查看原文选数据保护策略加解除掩码权限；出现日志组关联客户托管密钥失败，先查密钥策略是否授权 CloudWatch Logs 服务主体；出现日志写不进去先查角色的写日志权限与日志组是否存在。 | KMS 加密防的是没有密钥权限的访问，掩码防的是有日志读取权限但不应看到原文的人，两者解决不同问题。 | 中 |  | 未开始 | 【2026-12-28 练习复盘｜未覆盖新考点】本次未作答 1 题（几乎全未覆盖，已答题中未出现）：355。见 14_未覆盖新考点 / 15_新考点专项题。 |
| Domain 4：监控与日志 | 15% | 审计 | CloudTrail 与组织跟踪 | CloudTrail and Organization Trail | 管理事件、数据事件、洞察事件、组织跟踪、日志验证、事件数据存储 | CloudTrail 记录 AWS 账户中的 API 调用，包括调用者身份、时间、源 IP、请求参数与响应结果，是审计与安全取证的基础；组织跟踪把成员账户的事件统一投递到管理账户的桶。 | 事件分管理事件、数据事件与洞察事件。管理事件默认记录，数据事件如 S3 对象级操作与 Lambda 调用需显式开启且额外计费。事件历史保留九十天，长期留存要建跟踪并投递到 S3 与 CloudWatch Logs。日志文件验证用摘要文件检测篡改。组织跟踪由管理账户创建，成员账户不能修改或删除；事件数据存储提供基于 SQL 的长期查询。 | Trail、Management Events、Data Events、Insights Events、Organization Trail、Log File Validation、Event History、CloudTrail Lake | 安全团队要追踪是谁在凌晨删除了生产安全组规则，并保留一年以上的可查询记录。 | 题干出现谁调用了 API、审计操作记录、跨账户统一审计选 CloudTrail；S3 对象级操作没记录先确认数据事件是否开启；超过九十天要查 S3 或事件数据存储。 | CloudTrail 记录 API 调用，Config 记录资源配置及变更历史，二者互补但不能互相替代。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜有错/薄弱】已答 2 错 2 正确率 0.0%；未答 2。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 4：监控与日志 | 15% | 追踪 | X-Ray 与 OpenTelemetry | X-Ray and OpenTelemetry | 追踪与段、注解与元数据、采样规则、服务地图、ADOT 采集器、上下文传播 | AWS X-Ray 提供分布式追踪，把一次请求经过的每个服务记录为段与子段，生成服务地图并定位延迟与错误来源；OpenTelemetry 提供厂商中立的埋点标准，ADOT 负责采集并导出到 X-Ray。 | 追踪数据由 trace 组成，trace 内含 segment 与 subsegment，注解可被索引用于筛选，元数据只随追踪保存。采样规则由储备池与速率控制，默认每秒一个请求加百分之五。SDK 自动传播追踪头。ADOT Collector 接收 OTLP 数据，经处理后导出到 X-Ray 或 CloudWatch。ServiceLens 把追踪、指标与日志关联到同一视图。 | Trace、Segment、Subsegment、Annotation、Sampling Rule、Reservoir、ADOT、OTLP、Service Map、ServiceLens | 一次下单请求跨 API Gateway、Lambda、DynamoDB 与外部支付服务，需要定位是哪一跳拖慢了整体延迟。 | 题干出现跨服务延迟定位、服务地图、追踪 ID 选 X-Ray；出现厂商中立埋点、OTLP 选 OpenTelemetry 加 ADOT；追踪缺失先查 SDK 埋点、采样规则与写入权限，再查采集器状态。 | X-Ray 是追踪后端与分析界面，OpenTelemetry 是埋点与采集标准，二者可组合使用。 | 中 |  | 未开始 |  |
| Domain 4：监控与日志 | 15% | 容器观测 | 容器可观测性与托管 Prometheus | Container Insights, Managed Prometheus and Managed Grafana | Container Insights、增强可观测性、Prometheus 指标、托管 Prometheus 工作区、托管 Grafana、FireLens 与 Fluent Bit、ADOT | 容器环境的可观测性要覆盖集群、节点、服务、任务或 Pod 多个层级。CloudWatch Container Insights 自动采集 ECS 与 EKS 的性能指标与日志；Amazon Managed Service for Prometheus 托管 Prometheus 兼容的指标存储与查询，Amazon Managed Grafana 提供托管的可视化仪表盘。 | Container Insights 通过 CloudWatch 代理或 ADOT 采集 CPU、内存、网络、重启次数等指标，性能数据以嵌入式指标格式写入日志组，增强可观测性可细化到容器级别。ECS 日志常用 awslogs 驱动，或用 FireLens 加 Fluent Bit 路由到 CloudWatch、Firehose 或第三方。托管 Prometheus 通过远程写入接收指标，用 PromQL 查询，支持记录规则与告警管理器，无需自管存储扩缩。托管 Grafana 可同时接入 Prometheus、CloudWatch、X-Ray 等数据源，用 IAM Identity Center 或 SAML 做用户认证。 | Container Insights、Enhanced Observability、ADOT Collector、awslogs、FireLens、Fluent Bit、Amazon Managed Service for Prometheus、Remote Write、PromQL、Alert Manager、Amazon Managed Grafana、Data Source | EKS 团队已有 Prometheus 指标与 Grafana 仪表盘，希望迁到 AWS 托管服务，并在同一视图查看 CloudWatch 指标与追踪数据。 | 题干出现一键启用 ECS 或 EKS 集群级与任务级指标选 Container Insights；出现已有 Prometheus 指标、PromQL、免运维存储选托管 Prometheus；出现多数据源统一仪表盘选托管 Grafana；出现容器日志按规则路由到多个目标选 FireLens。 | 托管 Prometheus 负责存储与查询指标，托管 Grafana 只负责可视化，Container Insights 是 CloudWatch 原生的容器指标方案。 | 中 |  | 未开始 | 【2026-12-28 练习复盘｜有错/薄弱】已答 2 错 1 正确率 50.0%；未答 3。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 4：监控与日志 | 15% | 集中日志 | 集中日志与跨账户归档 | Centralized Logging and Cross-Account Archive | 日志归档账户、跨账户订阅、目标授权、Firehose 投递、对象锁、统一查询 | 集中日志把多账户、多服务的日志汇聚到专用日志归档账户，统一加密、保留与查询，既满足审计要求，又避免各账户各自为政导致日志缺失或被篡改。 | 常见架构是业务账户把日志组通过订阅过滤器发到日志归档账户的 Kinesis Data Streams 或 Firehose，再落 S3；CloudWatch Logs 跨账户订阅需要目标账户创建目标并授权来源账户。S3 桶用桶策略限制写入、开启版本控制与对象锁，KMS 密钥策略要允许各账户加密。Control Tower 的日志归档账户是典型实现。查询可用 Athena、OpenSearch 或 Security Lake。 | Log Archive Account、Cross-Account Subscription、Destination、Kinesis Firehose、S3 Object Lock、Bucket Policy、KMS Key Policy、Athena、Security Lake | 集团要求所有成员账户的 CloudTrail 与 VPC 流日志集中保存七年，且业务账户管理员无法删除。 | 题干出现多账户日志汇聚、审计归档、防止日志被删选集中日志账户加对象锁；跨账户订阅失败先查目标授权与 KMS 密钥策略，再查桶策略。 | 集中日志解决汇聚与留存，集中监控解决指标跨账户查看，两者用的授权机制不同。 | 高 |  | 未开始 |  |
| Domain 4：监控与日志 | 15% | 跨账户观测 | 跨账户可观测性与仪表盘 | Cross-Account Observability and Dashboards | 监控账户、源账户、OAM 接收器与链接、跨账户跨区域仪表盘、仪表盘共享、QuickSight 可视化 | 多账户环境需要在一个地方查看所有账户的指标、日志与追踪。CloudWatch 跨账户可观测性让中心监控账户直接查询源账户的遥测数据，仪表盘可跨账户跨区域汇总展示，QuickSight 则基于 Athena 等数据源做面向业务与管理层的分析报表。 | 跨账户可观测性在监控账户中创建接收器，源账户创建链接并选择共享的指标、日志组、追踪等数据，可借助 Organizations 或 StackSets 批量建立链接。建立后监控账户可直接对源账户数据建告警、跑 Logs Insights 查询、查看服务地图，无需复制数据。CloudWatch 仪表盘支持跨区域与跨账户小部件，并可共享给没有 AWS 账户的人员只读查看。QuickSight 适合长期趋势与业务报表，数据常经 Athena 查询 S3。 | Cross-Account Observability、Monitoring Account、Source Account、Observability Access Manager、Sink、Link、CloudWatch Dashboard、Cross-Region Dashboard、Dashboard Sharing、Amazon QuickSight、Athena | 平台团队负责五十个业务账户，希望在一个监控账户里统一查看指标、检索日志，并对跨账户调用链做排错。 | 题干出现中心账户统一查看多账户指标、日志与追踪且不复制数据选 CloudWatch 跨账户可观测性；出现批量让成员账户接入选组织集成或 StackSets；出现给管理层做业务报表选 QuickSight；只需集中存档日志选集中日志账户。 | 跨账户可观测性是就地查询共享数据，集中日志是把日志复制归档到日志账户，两者常同时存在。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜未覆盖新考点】本次未作答 1 题（几乎全未覆盖，已答题中未出现）：243。见 14_未覆盖新考点 / 15_新考点专项题。 |
| Domain 4：监控与日志 | 15% | 服务目标 | SLI SLO 与业务指标监控 | SLI, SLO and Business Metrics | 服务质量指标、目标值、错误预算、燃烧率、嵌入指标格式、仪表盘 | SLI 是衡量服务质量的可量化指标，如可用性、延迟与错误率；SLO 是 SLI 的目标值，如一个月内百分之九十九点九的成功率；错误预算则是允许的失败额度，用于平衡发布速度与稳定性。 | 可用性 SLI 常写成成功请求数除以总请求数，延迟 SLI 用低于阈值的请求占比。SLO 由目标值、时间窗口与统计口径组成，错误预算等于一减目标值乘以总请求。多窗口多燃烧率告警可在预算快速消耗时提前预警。业务指标如每分钟订单数、支付成功率可用嵌入指标格式从日志提取为自定义指标，再配仪表盘与告警。 | SLI、SLO、Error Budget、Burn Rate、Availability、Latency、Embedded Metric Format、Custom Metric、Dashboard | 团队要在发布频率与稳定性之间做量化取舍，并用订单成功率而不是仅 CPU 判断业务是否健康。 | 题干出现服务质量目标、错误预算、燃烧率选 SLI 与 SLO；出现从日志提取业务指标选嵌入指标格式；问为何不用 CPU 判断业务健康，答业务指标更贴近用户体验。 | SLI 是测量值，SLO 是目标，SLA 是对客户的合同承诺，三者层级不同。 | 中 |  | 未开始 |  |
| Domain 4：监控与日志 | 15% | 日志成本 | 日志保留导出与成本优化 | Log Retention, Export and Cost | 保留期、导出任务、低频日志类、Firehose 转换、S3 生命周期、Athena 分区 | 日志成本由摄入与存储两部分构成，长期全量保留既昂贵也低效。合理做法是按合规要求设置日志组保留期，把冷数据导出到 S3 并用生命周期转低频或归档，查询时再用 Athena 按需扫描。 | 日志组可设一天到十年的保留期，也可设为永不过期，过期自动删除。导出到 S3 用导出任务，适合批量归档但不实时。低频访问日志类降低存储单价，但不支持实时尾随等部分功能。Firehose 可把日志转成列式格式并压缩后写入 S3，配合分区显著降低 Athena 扫描量。指标过滤器与自定义指标按指标数计费，高基数要谨慎。 | Retention Policy、Export Task、Infrequent Access Log Class、Firehose、Parquet、S3 Lifecycle、Glacier、Athena Partition | 应用日志每天产生数 TB，只有最近三十天需要检索，合规要求保留一年，需要显著降低存储费用。 | 题干出现日志成本高、长期归档、按需查询选保留期加导出 S3 加 Athena；需要实时转发选订阅过滤器，批量归档选导出任务；低频日志类不能实时尾随。 | 保留期到期是删除，导出是复制到 S3，两者目的不同可同时使用。 | 中 |  | 未开始 |  |
| Domain 4：监控与日志 | 15% | 可用性监控 | 健康检查与合成监控 | Health Checks and Synthetic Monitoring | DNS 健康检查、目标组健康检查、健康阈值、合成金丝雀、故障转移路由 | 健康检查判断端点是否可用，是负载均衡摘除故障目标与 DNS 故障转移的依据；合成监控用模拟用户请求主动探测，能在真实用户受影响前发现可用性与性能问题。 | Route 53 健康检查支持 HTTP、HTTPS、TCP 与计算型，可绑定 CloudWatch 告警，标准间隔三十秒、快速十秒，连续失败达到阈值判定不健康。负载均衡目标组健康检查可配路径、端口、间隔、超时与健康阈值，Auto Scaling 可把负载均衡健康检查作为实例健康判据。CloudWatch Synthetics 用金丝雀按计划运行脚本，支持心跳、接口、断链与可视化监控，结果写入 S3 与 CloudWatch。 | Route 53 Health Check、Calculated Health Check、Failover Routing、Target Group Health Check、Healthy Threshold、ELB Health Check Type、CloudWatch Synthetics、Canary | 需要在不依赖真实流量的情况下，每分钟验证登录页与支付接口是否可用，并在故障时自动切换区域。 | 题干出现 DNS 层故障转移、健康检查驱动切换选 Route 53 健康检查；出现模拟用户探测、页面可用性选合成金丝雀；实例被误摘先查健康检查路径与阈值。 | Route 53 健康检查决定 DNS 是否返回该端点，负载均衡健康检查决定是否向该目标转发流量，层级不同。 | 中 |  | 未开始 | 【2026-12-28 练习复盘｜未覆盖新考点】本次未作答 1 题（几乎全未覆盖，已答题中未出现）：416。见 14_未覆盖新考点 / 15_新考点专项题。 |

## 05_事件响应

| 考试领域 | 领域权重 | 知识模块 | AWS 服务/技术 | 英文名称 | L4 子功能/组件 | 功能说明 | L5 技术原理/关键知识 | 关键配置/术语 | 典型业务场景 | DOP-C02 考试判断点 | 易混淆概念/区别 | 学习优先级 | 范围/版本备注 | 学习状态 | 个人笔记 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Domain 5：事件与事故响应 | 14% | 事件驱动 | EventBridge 事件驱动响应 | Amazon EventBridge | 事件总线、规则与事件模式、目标与重试、死信队列、归档重放、跨账户总线 | EventBridge 是托管的事件总线服务，它按事件模式把来自 AWS 服务、自定义应用与 SaaS 的事件内容匹配后，路由到 Lambda、SQS、SNS、Step Functions 或 Systems Manager Automation 等目标，从而实现事件驱动的自动响应与跨账户分发。 | 规则由事件模式与目标组成，模式中同一字段的多个值是或关系，不同字段是与关系，支持前缀、排除与存在性匹配。目标可配重试策略与死信队列，输入转换器可裁剪事件结构。事件总线支持跨账户资源策略、归档与重放，Schema Registry 管理事件结构。EventBridge Pipes 用于点对点源到目标的管道。 | Event Bus、Rule、Event Pattern、Target、Input Transformer、DLQ、Archive and Replay、Schema Registry、EventBridge Pipes、Cross-Account Bus | EC2 状态变为已停止时要自动通知值班并触发诊断脚本，且事件不能丢失。 | 题干出现事件路由、按事件内容触发、跨账户事件选 EventBridge；规则不触发先查事件模式字段名与事件总线，再查目标角色权限与死信队列。 | EventBridge 做内容路由与事件总线，SNS 做广播订阅，SQS 做缓冲队列，三者可串联。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜有错/薄弱】已答 5 错 2 正确率 60.0%；未答 9。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 5：事件与事故响应 | 14% | 事件驱动 | AWS Health 事件集成 | AWS Health Events with EventBridge | 账户健康事件、问题与计划变更、账户通知、组织视图、委派管理员、Health API、凭证泄露事件 | AWS Health 提供与本账户资源直接相关的服务事件、计划维护与账户通知，例如实例计划退役、底层硬件故障或检测到访问密钥公开泄露。把这些事件经 EventBridge 接入通知与自动化流程，可以在影响发生前处理，而不是等用户报障。 | Health 事件以 aws.health 为来源投递到 EventBridge，可按服务、事件类型代码与类别筛选，类别包括问题、计划变更与账户通知；全局事件通常在美国东部区域接收。组织视图可由管理账户或委派管理员汇总全组织事件。Health API 需要商业版或企业版支持计划，EventBridge 集成没有此要求。AWS 发现访问密钥公开泄露时会发出 AWS_RISK_CREDENTIALS_EXPOSED 事件，可触发自动化删除密钥、查询 CloudTrail 中该密钥的近期调用并通知安全团队。 | AWS Health、aws.health、eventTypeCode、Issue、Scheduled Change、Account Notification、Organizational View、Delegated Administrator、AWS Health API、AWS_RISK_CREDENTIALS_EXPOSED、AWS Health Dashboard | 计划维护会让部分实例在两周后退役，团队希望在维护前自动停止再启动这些实例以迁移到新硬件，并通知负责人。 | 题干出现实例计划退役、计划维护自动处理、服务故障通知选 Health 事件加 EventBridge；出现访问密钥在公开仓库泄露后自动响应选 AWS_RISK_CREDENTIALS_EXPOSED 事件触发自动化；出现全组织统一查看健康事件选组织视图；调用 Health API 报错先查支持计划。 | AWS Health 反映 AWS 侧影响你资源的事件，CloudWatch 告警反映你自己指标的异常，CloudTrail 记录 API 调用。 | 高 |  | 未开始 |  |
| Domain 5：事件与事故响应 | 14% | 事件驱动 | Kinesis 事件流处理 | Event Streaming with Kinesis Data Streams | 分片与分区键、按需与预置模式、数据保留与回放、增强扇出、Lambda 事件源映射、拆分批次、失败目的地 | Kinesis Data Streams 是持久化、可回放的实时事件流，数据按分区键进入分片并在分片内保持顺序，多个消费者可以独立读取同一份数据。它适合点击流、日志与交易事件等高吞吐有序场景，是与队列、发布订阅并列的事件驱动处理模式。 | 每个分片写入上限约为每秒 1 MB 或 1000 条记录，增强扇出让每个消费者独享读取吞吐。热点分区键会造成单分片限流。数据默认保留二十四小时，最长三百六十五天，可按时间回放。Lambda 事件源映射出错时整批重试并阻塞该分片，需配置最大重试次数、记录最大年龄、出错拆分批次与失败目的地，并可提高并行化因子。 | Shard、Partition Key、On-Demand Mode、Provisioned Mode、Retention Period、Enhanced Fan-Out、ProvisionedThroughputExceededException、Event Source Mapping、BisectBatchOnFunctionError、MaximumRetryAttempts、On-Failure Destination、ParallelizationFactor、IteratorAge | 交易事件需要按账户顺序处理，风控、审计、报表三个系统各自独立消费，并能回放过去三天的数据。 | 题干出现有序处理、多个消费者独立读取、可回放选 Kinesis Data Streams；出现单条坏记录阻塞整个分片选拆分批次加最大重试与失败目的地；出现消费者延迟升高看迭代器年龄并提高并行化因子或分片数；出现写入限流先查热点分区键。 | SQS 消息被消费删除后不可回放，Kinesis 在保留期内可供多个消费者重复读取；SNS 是推送扇出，不保存数据。 | 中 |  | 未开始 | 【2026-12-28 练习复盘｜有错/薄弱】已答 2 错 1 正确率 50.0%；未答 1。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 5：事件与事故响应 | 14% | 自动修复 | Lambda 与 Step Functions 修复编排 | Remediation Orchestration | 幂等修复、预留并发、死信队列、状态机、重试与捕获、人工审批 | 自动修复通常由事件触发 Lambda 调用 AWS 接口完成单步动作，复杂场景用 Step Functions 编排多步流程，加入等待、重试、条件分支与人工审批，保证修复过程可观测、可回退，并保留完整审计记录。 | Lambda 修复函数要幂等，避免重复事件造成重复操作，可用 DynamoDB 条件写入或事件 ID 去重；要设置预留并发防止修复风暴耗尽账户并发；失败进入死信队列或目标。Step Functions 标准工作流适合长流程与审计，快速工作流适合高并发短流程，支持重试、捕获、等待与回调任务令牌。执行角色遵循最小权限，只允许必要的实例、SSM 或标签操作。 | Remediation Lambda、Idempotency、Reserved Concurrency、DLQ、Step Functions、Retry、Catch、Wait、Task Token、Least Privilege | 检测到实例被标记为隔离后，需要先打快照、再解绑角色、最后通知安全团队，任一步失败要停止并告警。 | 题干出现多步修复、失败停止、人工审批选 Step Functions；出现重复事件导致重复操作选幂等设计；修复函数被限流先查预留并发与账户配额。 | Lambda 适合单步快速修复，Step Functions 适合有状态多步编排，EventBridge 只负责触发不负责流程状态。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜未覆盖新考点】本次未作答 2 题（几乎全未覆盖，已答题中未出现）：265,337。见 14_未覆盖新考点 / 15_新考点专项题。 |
| Domain 5：事件与事故响应 | 14% | 自动修复 | Config 规则自动修复 | AWS Config Rule Remediation | 触发类型、托管规则与自定义规则、修复配置、自动与手动修复、重试次数、修复参数、合规包修复 | AWS Config 规则发现不合规资源后，可通过修复配置关联一个 Systems Manager Automation 文档，以手动或自动方式把资源改回期望状态，形成检测加修复的闭环，是处理非期望状态与持续合规的标准做法。 | 规则触发分配置变更触发与周期触发两种，自定义规则可用 Lambda 或 Guard 编写。修复配置指定 Automation 文档、参数与执行角色，资源 ID 可作为动态参数传入。自动修复可设最大自动尝试次数与重试间隔，失败时资源保持不合规。执行角色需信任 Systems Manager 并具备修改资源的权限。合规包可同时打包规则与修复动作并经组织下发。评估结果也会发到 EventBridge，可接入 Step Functions 等更复杂流程。 | Configuration Change Trigger、Periodic Trigger、Managed Rule、Custom Lambda Rule、Custom Policy Rule、Remediation Configuration、Automatic Remediation、MaximumAutomaticAttempts、RetryAttemptSeconds、AutomationAssumeRole、AWS-DisableS3BucketPublicReadWrite、Conformance Pack | 任何账户中出现对全网开放 22 端口的安全组规则时，需要在几分钟内自动删除该规则并保留合规历史。 | 题干出现检测到不合规资源后自动改回且开发量最少选 Config 规则加自动修复关联 SSM Automation 文档；修复没有执行先查执行角色权限与参数映射；出现需要人工确认再修复选手动修复或 Automation 审批步骤；出现定时检查选周期触发。 | Config 修复是在资源产生后纠正，SCP 与 Hooks 是事前阻止；Config 自身不改资源，修改动作由 Automation 文档完成。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜有错/薄弱】已答 6 错 3 正确率 50.0%；未答 4。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 5：事件与事故响应 | 14% | 舰队管理 | Run Command 与 Session Manager | Systems Manager Run Command and Session Manager | 命令文档、标签目标、并发与错误阈值、输出到 S3、会话日志、端口转发、混合激活、默认主机管理配置 | Systems Manager Run Command 无需登录即可对大量托管节点批量执行命令或脚本，Session Manager 提供无需开放入站端口与堡垒机的交互式会话。两者都以 IAM 控制权限并留存审计记录，是响应事件、批量变更配置与安全排障的主要工具。 | Run Command 按实例 ID、标签或资源组选择目标，用并发数与错误阈值控制速率，错误达到阈值即停止；输出可写入 S3 或 CloudWatch Logs，状态变化可发 SNS 或 EventBridge 事件。Session Manager 由 SSM Agent 建立出站连接，无需入站规则与 SSH 密钥，会话可用 KMS 加密并记录到 S3 或 CloudWatch Logs，还支持端口转发。本地服务器通过混合激活纳管。默认主机管理配置免去逐台附加实例配置文件。私有子网需要 ssm、ssmmessages、ec2messages 接口端点。 | Run Command、AWS-RunShellScript、Targets、MaxConcurrency、MaxErrors、Session Manager、Session Logging、Port Forwarding、Hybrid Activation、Managed Node、Default Host Management Configuration、VPC Interface Endpoint | 安全团队要求关闭所有实例的 22 端口，运维仍需在故障时登录排查，并完整记录每次会话执行的命令。 | 题干出现不开放 SSH、不用堡垒机、记录会话命令选 Session Manager；出现对上千台实例批量执行且要控制失败扩散选 Run Command 的并发与错误阈值；实例不在托管节点列表先查 SSM Agent、实例角色与私有子网端点；本地服务器纳管选混合激活。 | Run Command 是一次性批量执行，State Manager 按计划维持状态，Session Manager 是交互式登录，三者都依赖 SSM Agent。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜低覆盖预警】已答 2/5，未答 3，正确率 100.0%。建议补做剩余题并验证。 |
| Domain 5：事件与事故响应 | 14% | 告警分发 | 告警到工单与聊天自动化 | Alerting to Ticketing and Chat | 主题订阅、消息过滤、聊天机器人、响应计划、升级策略、工单集成 | 告警产生后需要送达正确的人：SNS 负责主题分发，AWS Chatbot 把告警推送到 Slack 或 Teams，Incident Manager 按响应计划呼叫值班并升级，也可通过 EventBridge 与 Lambda 创建外部工单，整个链路要保证告警不丢、通知可达、升级及时。 | SNS 支持邮件、HTTPS、Lambda、SQS 订阅与消息过滤，Chatbot 用 SNS 主题或 CloudWatch 告警作为来源，通过 IAM 角色访问聊天平台，可配置护栏限制命令。Incident Manager 的响应计划绑定联系人、升级计划与运行手册，告警可自动创建事故并拉起战情室。工单集成一般用 EventBridge 规则匹配告警事件，再由 Lambda 调用工单系统接口，需处理重试与去重。 | SNS Topic、Subscription、Message Filtering、AWS Chatbot、Incident Manager、Response Plan、Escalation Plan、Runbook、ServiceNow、Jira | 夜间数据库告警要自动呼叫值班 DBA，同时在团队频道发消息并创建工单，十分钟未确认则升级。 | 题干出现推送到 Slack 或 Teams 选 Chatbot；出现值班表、升级、战情室选 Incident Manager；出现创建外部工单、调用工单接口选 EventBridge 加 Lambda；告警未送达先查订阅确认与主题策略。 | SNS 只负责分发，不负责值班升级；Incident Manager 负责人与流程，Chatbot 负责聊天呈现。 | 中 | AWS Chatbot 已于 2025 年 2 月更名为 Amazon Q Developer in chat applications；Incident Manager 自 2025 年 11 月 7 日起不再接受新客户，现有客户可继续使用，AWS 建议新用户改用 OpsCenter 或合作伙伴值班工具。 | 未开始 | 【2026-12-28 练习复盘｜有错/薄弱】已答 1 错 1 正确率 0.0%；未答 2。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 5：事件与事故响应 | 14% | 事故管理 | 事故分级与运行手册 | Incident Severity and Runbooks | 运维事项、事故生命周期、严重度、响应计划、时间线、复盘 | 事故管理把告警转化为有分级、有负责人、有记录的事件。Systems Manager OpsCenter 用运维事项跟踪工作，Incident Manager 管理事故生命周期，运行手册把处置步骤固化为可执行文档，减少临场决策。 | 运维事项有状态、严重度、来源与关联资源，可按运行手册自动收集诊断信息。Incident Manager 的事故记录时间线、影响范围、参与人与沟通记录，支持严重度分级与事后分析。运行手册可用 SSM 文档实现自动化步骤，也可用文档记录人工步骤。事故分级依据影响面与业务损失，常见按影响面分为多级，分级决定通知范围与响应时限。 | OpsCenter、OpsItem、Incident Manager、Severity、Response Plan、Runbook、Timeline、Post-Incident Analysis、SEV1 | 支付成功率跌破阈值时需要自动开事故、拉齐相关团队、记录处置时间线，并在结束后输出复盘。 | 题干出现运维事项跟踪、诊断信息收集选 OpsCenter；出现事故分级、值班升级、时间线选 Incident Manager；问如何减少临场决策选预置运行手册；OpsCenter 偏工单。 | OpsCenter 管运维事项，Incident Manager 管事故响应流程，前者偏工单后者偏战情室。 | 中 | Incident Manager 自 2025 年 11 月 7 日起不再对新客户开放且不再增加新功能，现有客户可继续使用；考纲仍以 OpsCenter 与 Incident Manager 为考点。 | 未开始 |  |
| Domain 5：事件与事故响应 | 14% | 自愈 | 自愈与故障转移 | Self-Healing and Failover | 健康检查类型、替换不健康实例、自动恢复、数据库故障转移、DNS 切换 | 自愈让系统在无人干预下从故障恢复：Auto Scaling 依据健康检查替换实例，EC2 自动恢复把故障实例迁到新硬件，Route 53 与负载均衡把流量切到健康端点，数据库由多可用区自动提升。 | Auto Scaling 健康检查类型可选 EC2 或负载均衡，负载均衡检查失败会触发替换；实例预热与健康检查宽限期避免新实例被误杀。EC2 状态检查失败可配置恢复动作，保留实例 ID、私有 IP 与弹性 IP，适用于宿主级故障。RDS 多可用区与 Aurora 在主实例故障时自动提升。Route 53 故障转移路由依赖健康检查，主端点不健康时返回备用端点。 | Health Check Type、Replace Unhealthy、Health Check Grace Period、EC2 Auto Recovery、Status Check、RDS Failover、Route 53 Failover、Deregistration Delay | 单台实例宿主故障时希望在几分钟内自动恢复，且不改变实例标识与固定 IP。 | 题干出现宿主故障自动迁移、保留实例 ID 选 EC2 自动恢复；出现实例不健康被替换选 Auto Scaling 健康检查；出现 DNS 切到备用区域选 Route 53 故障转移；先确认健康检查类型。 | EC2 自动恢复针对宿主故障，Auto Scaling 替换针对实例或应用不健康，二者触发条件不同。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜有错/薄弱】已答 1 错 1 正确率 0.0%；未答 2。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 5：事件与事故响应 | 14% | 根因分析 | 根因分析与故障定位 | Root Cause Analysis | 变更审计、调用链、网络日志、日志关联、配置时间线、排错顺序 | 根因分析从症状出发，沿变更、依赖与网络三条线索定位问题。CloudTrail 查谁改了什么，X-Ray 查请求在哪一跳变慢，VPC 流日志查网络是否丢包或被拒绝，日志与指标补全时间线。 | 推荐顺序是先确认影响面与时间点，再用 CloudTrail 查同期变更，接着看依赖服务的错误率与延迟，随后用流日志判断安全组、网络访问控制列表或路由问题，最后回到应用日志验证。VPC 流日志记录五元组、字节数、接受或拒绝，不记录包内容。Logs Insights 可按请求 ID 关联多服务日志。Config 时间线可还原资源配置变化。 | CloudTrail Event History、VPC Flow Logs、ACCEPT/REJECT、Five-Tuple、X-Ray Service Map、Logs Insights、Config Timeline、AWS Health | 凌晨发布后接口错误率上升，需要判断是新版本缺陷、权限变更还是网络策略导致的。 | 题干出现谁改了什么选 CloudTrail；出现请求链路哪一跳慢选 X-Ray；出现连接超时、被拒绝选 VPC 流日志；排错顺序先变更后依赖再网络，先看发布时间线。 | 流日志只看网络层元数据，看不到应用错误；CloudTrail 只看 API 调用，看不到网络丢包。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜有错/薄弱】已答 1 错 1 正确率 0.0%；未答 1。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 5：事件与事故响应 | 14% | 根因分析 | ECS 与 EKS 故障排查 | Troubleshooting Amazon ECS and Amazon EKS | 任务停止原因、镜像拉取失败、资源初始化错误、内存超限退出码、Pod 事件、CrashLoopBackOff、调度挂起、控制平面日志 | 容器故障通常表现为任务或 Pod 反复重启、卡在挂起状态或无法拉取镜像。排查要从调度与容量、镜像与凭证、网络、资源限制、健康检查几个方向逐层定位，ECS 看服务事件与任务停止原因，EKS 看 Pod 事件与容器日志。 | ECS 中 CannotPullContainerError 多为执行角色缺少 ECR 权限，或私有子网没有 NAT 与端点；ResourceInitializationError 常见于拉取 Secrets Manager 机密或初始化日志配置失败；退出码 137 通常是内存超限被终止；健康检查宽限期过短会让启动慢的任务被反复替换。EKS 用 kubectl describe 看事件：ImagePullBackOff 查镜像与节点权限，CrashLoopBackOff 查应用日志与探针，Pending 查资源请求与节点容量。Pod 调用 AWS 被拒查 IRSA 或 Pod Identity。ECS Exec 可进入容器调试。 | stoppedReason、CannotPullContainerError、ResourceInitializationError、Exit Code 137、Task Execution Role、Task Role、healthCheckGracePeriodSeconds、ECS Exec、ImagePullBackOff、CrashLoopBackOff、Pending、IRSA、EKS Pod Identity、Control Plane Logging | 新上线的 Fargate 服务任务启动几十秒后就停止，控制台提示无法从私有仓库拉取镜像，服务始终达不到期望数量。 | 题干出现 Fargate 拉取镜像失败选检查执行角色与 ECR 端点或 NAT；出现启动慢的任务被反复替换选延长健康检查宽限期；出现退出码 137 选提高内存限制；出现 Pod 挂起查资源请求与节点扩容；出现容器内应用调用 AWS 被拒查任务角色而非执行角色。 | 执行角色供 ECS 代理拉镜像、取机密、写日志，任务角色供容器内应用调用 AWS 服务，两者最常被混淆。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜有错/薄弱】已答 4 错 2 正确率 50.0%；未答 4。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 5：事件与事故响应 | 14% | 根因分析 | Auto Scaling 活动与生命周期排查 | Troubleshooting EC2 Auto Scaling Activities | 扩缩活动历史、启动失败原因、挂起进程、生命周期钩子等待、心跳超时、备用状态、缩容保护、暖池 | Auto Scaling 故障表现为不扩容、实例启动后很快被终止、反复替换或缩容时误删关键实例。扩缩活动历史记录了每次启动与终止的原因与错误信息，结合挂起进程、生命周期钩子与健康检查设置，通常能快速定位根因。 | 活动历史会给出启动失败原因，如镜像不可用、实例类型在该可用区容量不足、vCPU 配额不足。被挂起的 Launch、Terminate、HealthCheck 等进程会让组停止相应行为。生命周期钩子使实例停在等待状态，超时后按默认结果继续或放弃，需调用完成生命周期动作或发送心跳延长。维护单台实例可置为备用状态，缩容保护防止关键实例被终止，暖池预先初始化实例。 | Scaling Activity、DescribeScalingActivities、StatusMessage、InsufficientInstanceCapacity、Suspended Processes、Lifecycle Hook、Pending:Wait、Terminating:Wait、HeartbeatTimeout、CompleteLifecycleAction、Standby、Scale-In Protection、Warm Pool | 促销期间 Auto Scaling 组持续尝试扩容但实例数不变，同时有实例在启动几分钟后被终止。 | 题干出现不扩容先看活动历史中的失败原因与 vCPU 配额；出现实例长时间停在等待状态查生命周期钩子与完成动作；出现维护期间实例被替换选备用状态或挂起健康检查进程；出现扩容太慢选暖池；出现缩容误删主节点选缩容保护。 | 挂起进程影响整个组的行为，备用状态与缩容保护只作用于指定实例；暖池缩短启动耗时，但不提高最大容量。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜未覆盖新考点】本次未作答 2 题（几乎全未覆盖，已答题中未出现）：73,165。见 14_未覆盖新考点 / 15_新考点专项题。 |
| Domain 5：事件与事故响应 | 14% | 容量与配额 | Trusted Advisor 与服务配额监控 | AWS Trusted Advisor and Service Quotas | 检查类别、服务限制检查、Trusted Advisor 事件、服务配额、使用量指标、配额告警、配额申请模板、Compute Optimizer | 很多故障并非代码问题，而是触达了服务配额，或存在单点、过度开放的安全组等隐患。Trusted Advisor 按成本、性能、安全、容错、服务限制与运维卓越给出检查建议，Service Quotas 集中查看与申请配额，并能基于使用量指标在接近上限前告警。 | 基本与开发者支持计划只能使用部分核心检查，完整检查与相关接口需要商业版或企业版支持计划。Trusted Advisor 检查状态变化会以事件发到 EventBridge，需在美国东部区域接收。Service Quotas 把许多服务的使用量发布到 AWS/Usage 命名空间，可用 SERVICE_QUOTA 指标数学函数计算使用率并告警。组织可配置配额申请模板，新账户创建时自动提交提额申请。Compute Optimizer 基于利用率给出 EC2、EBS、Lambda 等资源的规格建议。 | AWS Trusted Advisor、Check Category、Service Limits、EventBridge Event、Service Quotas、AWS/Usage、SERVICE_QUOTA、Quota Request Template、AWS Compute Optimizer、Rightsizing | 大促扩容时因 vCPU 配额不足导致实例无法启动，团队希望以后在使用率达到八成时就提前告警并申请提额。 | 题干出现接近配额时提前告警选 Service Quotas 使用量指标加 SERVICE_QUOTA 告警；出现新账户自动提额选配额申请模板；出现自动响应 Trusted Advisor 检查结果选 EventBridge 并注意美国东部区域；完整检查不可用先查支持计划；出现规格优化建议选 Compute Optimizer。 | Trusted Advisor 做跨领域的最佳实践检查，Service Quotas 管理配额数值与申请，Compute Optimizer 专注资源规格优化。 | 中 |  | 未开始 | 【2026-12-28 练习复盘｜未覆盖新考点】本次未作答 1 题（几乎全未覆盖，已答题中未出现）：182。见 14_未覆盖新考点 / 15_新考点专项题。 |
| Domain 5：事件与事故响应 | 14% | 安全响应 | 安全事件响应 | Security Incident Response | 威胁检测、发现聚合、行为图调查、自动遏制、证据保全 | 安全事件响应把检测、分级、遏制、取证与恢复串成流程。GuardDuty 发现威胁，Security Hub 聚合发现并对照标准评分，Detective 用行为图调查实体关系，EventBridge 触发自动隔离与取证，形成可执行的响应闭环。 | GuardDuty 基于威胁情报、异常行为与恶意软件检测，覆盖 EC2、S3、EKS、RDS 等数据源，发现以统一格式进入 Security Hub。Security Hub 聚合多账户多区域发现，支持 CIS、PCI DSS 与 AWS 基础安全最佳实践标准。Detective 构建行为图，关联 CloudTrail、VPC 流日志与 GuardDuty 发现。自动遏制可修改安全组、隔离实例、禁用访问密钥并打隔离标签，同时保留快照作为证据。 | GuardDuty、Security Hub、ASFF、Detective、Behavior Graph、Finding、Security Standard、Quarantine、Evidence Preservation | GuardDuty 报告某实例正在与已知恶意 IP 通信，需要在不破坏证据的前提下快速隔离。 | 题干出现威胁检测选 GuardDuty；出现多账户发现聚合与合规评分选 Security Hub；出现调查实体行为关系选 Detective；自动隔离用 EventBridge 加 Lambda，GuardDuty 发现可自动触发，先隔离再取证。 | GuardDuty 负责发现威胁，Security Hub 负责聚合与评分，Detective 负责调查，Inspector 负责漏洞。 | 高 |  | 未开始 |  |
| Domain 5：事件与事故响应 | 14% | 变更回滚 | 变更失败回滚 | Change Failure Rollback | 自动回滚、告警触发回滚、上一稳定版本、栈回滚、特性开关、数据库兼容 | 变更失败回滚要能快速回到已知良好状态。应用层用 CodeDeploy 自动回滚或重新部署上一版本，基础设施层用 CloudFormation 回滚，配置层用特性开关关闭新功能，数据库变更则需设计为向后兼容。 | CodeDeploy 可配置部署失败或 CloudWatch 告警触发自动回滚，回滚本质是重新部署上一次成功修订。CloudFormation 更新失败默认回滚到上一栈状态，更新回滚失败需人工介入跳过问题资源。特性开关把发布与上线解耦，关闭开关即可停止新逻辑。数据库用扩展与收缩模式，先加列后切换读写再删旧列，避免回滚时数据不兼容。 | Automatic Rollback、Last Known Good Revision、Alarm-Based Rollback、Stack Rollback、UPDATE_ROLLBACK_FAILED、Feature Flag、Expand-Contract Migration | 新版本上线后错误率报警，需要在五分钟内恢复旧版本，且数据库结构变更不能阻碍回滚。 | 题干出现部署失败自动恢复、告警触发回退选 CodeDeploy 自动回滚；出现栈更新失败选 CloudFormation 回滚；出现数据库迁移无法回退选扩展收缩模式。 | 重新部署旧版本是应用回滚，CloudFormation 回滚是基础设施回滚，二者要分别设计。 | 高 |  | 未开始 |  |
| Domain 5：事件与事故响应 | 14% | 灾备演练 | 灾难恢复演练与事后复盘 | DR Drills and Postmortem | 备份恢复、指示灯、暖备、多活、恢复目标、故障注入、无指责复盘 | 灾难恢复演练验证备份可恢复、切换可执行、人员知道步骤。演练按备份恢复、指示灯、暖备、多活四种策略设计，用故障注入验证假设，用 Resilience Hub 评估缺口，事后复盘把发现转为改进项。 | 四种策略的恢复时间目标与成本依次上升：备份恢复最便宜但恢复最慢，指示灯只保留核心数据与配置，暖备运行缩小版生产环境，多活同时承载流量。演练要定义范围、成功标准与停止条件，避免影响真实用户。Resilience Hub 可评估应用弹性并给出建议。复盘强调无指责，输出时间线、根因、影响与带负责人的行动项，并跟踪闭环。 | Backup and Restore、Pilot Light、Warm Standby、Multi-Site Active/Active、RTO、RPO、AWS Resilience Hub、Game Day、Blameless Postmortem | 监管要求每年至少演练一次区域级故障切换，并证明关键业务能在四小时内恢复。 | 题干出现成本最低、恢复最慢选备份恢复；出现核心数据常驻、应用按需拉起选指示灯；出现缩小版环境常开选暖备；出现零停机选多活。 | 恢复时间目标是恢复所需时长，恢复点目标可容忍的数据丢失量，两者由不同策略与成本决定。 | 中 |  | 未开始 |  |

## 06_安全与合规

| 考试领域 | 领域权重 | 知识模块 | AWS 服务/技术 | 英文名称 | L4 子功能/组件 | 功能说明 | L5 技术原理/关键知识 | 关键配置/术语 | 典型业务场景 | DOP-C02 考试判断点 | 易混淆概念/区别 | 学习优先级 | 范围/版本备注 | 学习状态 | 个人笔记 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Domain 6：安全与合规 | 17% | 身份与权限 | IAM 最小权限与角色设计 | IAM Least Privilege and Role Design | 身份策略、资源策略、权限边界、服务控制策略、会话策略、标签授权 | 最小权限要求主体只拥有完成任务所需的动作与资源。IAM 通过身份策略、资源策略、权限边界、服务控制策略与会话策略共同求值，显式拒绝优先，最终结果是各层允许的交集。 | 策略求值顺序为服务控制策略限定范围，资源策略与身份策略授予权限，权限边界与会话策略进一步收窄，任一显式拒绝直接拒绝。权限边界用于给角色设上限，不能单独授予权限。基于标签的访问控制用主体标签与资源标签做条件匹配，减少策略数量。IAM Access Analyzer 可生成基于 CloudTrail 的最小权限策略、识别未使用权限并校验策略语法。 | Identity Policy、Resource Policy、Permission Boundary、SCP、Session Policy、Explicit Deny、ABAC、Access Analyzer、iam:PassRole | 持续集成角色当前拥有星号权限，需要收敛为只能读写指定桶与部署指定栈。 | 题干出现权限过大、按标签授权、策略上限选最小权限加权限边界或标签授权；拒绝访问先看显式拒绝与服务控制策略，再看权限边界，最后看资源策略。 | 权限边界只设上限不授予权限，服务控制策略限制整个账户或组织单元，二者作用范围不同。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜高频错误】已答 23 错 15 正确率 34.8%；未答 14。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 6：安全与合规 | 17% | 身份与权限 | 跨账户访问与信任策略 | Cross-Account Access | 角色信任策略、临时凭证、外部 ID、来源账户与来源 ARN、资源策略、组织条件 | 跨账户访问通过信任策略允许其他账户的主体代入角色获取临时凭证，或用资源策略直接授权。信任策略要限定主体、外部 ID 与来源账户，防止混淆代理问题。 | 角色信任策略的主体指定可代入的账户或角色，条件常用外部 ID、来源账户与来源 ARN 限制来源。代入后获得临时凭证，默认一小时、可延长。跨账户资源访问也可用 S3、SQS、SNS、KMS、ECR 的资源策略直接授权。Organizations 可用主体组织 ID 条件限制仅组织内主体。角色链式调用受会话时长限制。 | Trust Policy、AssumeRole、ExternalId、SourceAccount、SourceArn、PrincipalOrgID、Resource Policy、Confused Deputy、Role Chaining | 第三方监控厂商需要读取账户指标，但不能访问其他客户数据，需要防止混淆代理。 | 题干出现跨账户角色、临时凭证、第三方访问选 AssumeRole 加信任策略；出现混淆代理或要求外部 ID 选条件加外部 ID；访问被拒先查信任策略与资源策略。 | 信任策略定义谁能代入角色，身份策略定义代入后能做什么，两者都要正确才生效。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜高频错误】已答 5 错 4 正确率 20.0%；未答 2。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 6：安全与合规 | 17% | 身份与权限 | IAM Identity Center 与身份联合 | AWS IAM Identity Center and Identity Federation | 身份源、外部 IdP、SAML 2.0、SCIM 自动预置、权限集、账户分配、访问门户、属性访问控制、MFA | IAM Identity Center 为多账户环境提供统一的人员登录入口：连接企业身份源后，用权限集定义访问权限，再把用户或组分配到账户，用户通过访问门户或命令行获取各账户的临时凭证，免去在每个账户创建 IAM 用户与长期密钥。 | 身份源可选内置目录、Active Directory 或外部 IdP，外部 IdP 通过 SAML 2.0 认证、通过 SCIM 自动同步用户与组。权限集是角色模板，分配到账户后在成员账户中生成受管理的 IAM 角色，这些角色不应手工修改。来自 IdP 的属性可用于属性访问控制。可强制 MFA，并可把管理委派给成员账户。命令行用 aws configure sso 与 aws sso login 获取短期凭证。应用与机器身份仍用 IAM 角色或 IAM 身份提供商联合。 | IAM Identity Center、Identity Source、External IdP、SAML 2.0、SCIM、Permission Set、Account Assignment、AWSReservedSSO Role、AWS Access Portal、ABAC、aws sso login、Delegated Administrator | 公司已用 Okta 管理员工身份，希望员工用同一账号登录八十个 AWS 账户，离职时在 Okta 停用即自动失去全部访问。 | 题干出现多账户集中登录、企业 IdP、自动同步用户与组选 Identity Center 加 SAML 与 SCIM；出现按部门等属性授权选属性访问控制；直接修改成员账户中的 AWSReservedSSO 角色是错误做法，应修改权限集；单个应用的联合登录才考虑 IAM 身份提供商。 | 权限集是模板，分配后才在账户中生成角色；Identity Center 管人员访问，IAM 角色与 OIDC 联合更多用于机器身份。 | 高 | 原名 AWS Single Sign-On，2022 年更名为 IAM Identity Center，旧题可能仍称 AWS SSO。 | 未开始 | 【2026-12-28 练习复盘｜有错/薄弱】已答 2 错 1 正确率 50.0%；未答 4。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 6：安全与合规 | 17% | 身份与权限 | IAM Access Analyzer 访问分析 | IAM Access Analyzer | 外部访问分析器、信任区域、未使用访问分析、策略校验、策略生成、自定义策略检查、归档规则 | IAM Access Analyzer 用自动推理分析资源策略与身份权限，找出可被组织或账户之外主体访问的 S3 桶、KMS 密钥、IAM 角色等资源，识别长期未使用的角色、密钥与权限，并能在流水线中校验新策略是否引入不应有的访问。 | 外部访问分析器以账户或组织为信任区域，资源策略允许区域外主体访问即生成发现。未使用访问分析器识别未使用的角色、访问密钥、密码与权限。策略生成基于 CloudTrail 记录的实际调用生成最小权限策略模板。自定义策略检查可在 CI 流水线中判断新策略是否新增访问、是否授予敏感动作或允许公开访问，不满足即让构建失败。 | IAM Access Analyzer、External Access Analyzer、Zone of Trust、Unused Access Analyzer、Archive Rule、Policy Validation、Policy Generation、CheckNoNewAccess、CheckAccessNotGranted、CheckNoPublicAccess、Finding | 安全团队希望在合并请求阶段自动拦截任何会把 S3 桶开放给外部账户的策略变更，并定期清理半年未用的角色。 | 题干出现找出可被外部账户或公开访问的资源选外部访问分析器；出现清理未使用的角色与权限选未使用访问分析；出现根据实际调用生成最小权限策略选策略生成；出现在流水线中阻止权限扩大选自定义策略检查。 | Access Analyzer 分析策略可能授予的访问路径，GuardDuty 检测实际发生的可疑行为，Config 评估资源配置是否合规。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜有错/薄弱】已答 1 错 1 正确率 0.0%；未答 0。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 6：安全与合规 | 17% | 密钥管理 | Secrets Manager 凭证轮换 | Secrets Manager Rotation | 轮换函数、四步流程、版本阶段、轮换计划、多用户轮换、跨区域复制 | Secrets Manager 通过轮换 Lambda 定期更换凭证，按创建、写入、测试、完成四步推进版本阶段，应用始终读取当前版本，从而在不改代码的情况下完成凭证轮换，并保留版本历史便于回退。 | 轮换函数实现创建、写入、测试、完成四个方法：先创建待定版本，再在目标数据库修改密码，用新凭证测试连接，最后把待定版本提升为当前版本、旧版本降为上一版本。轮换计划可用天数或 cron 表达式，需在轮换窗口内完成。多用户轮换交替更新两个用户，避免单用户锁死。跨区域复制把密钥同步到其他区域。 | Rotation Lambda、createSecret、setSecret、testSecret、finishSecret、AWSPENDING、AWSCURRENT、RotationRules、Multi-User Rotation、Replication | RDS 数据库密码要求每三十天自动更换，且应用不能重启、不能出现连接失败。 | 题干出现凭证自动轮换、版本阶段、数据库密码选 Secrets Manager；轮换失败先查 Lambda 能否访问数据库、KMS 权限与轮换窗口，再看待定版本状态与网络连通性。 | Parameter Store 只能存密钥不能轮换，Secrets Manager 的轮换依赖 Lambda 与目标系统配合。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜未覆盖新考点】本次未作答 1 题（几乎全未覆盖，已答题中未出现）：433。见 14_未覆盖新考点 / 15_新考点专项题。 |
| Domain 6：安全与合规 | 17% | 加密 | KMS 与 ACM 加密管理 | KMS and ACM | 客户主密钥、信封加密、密钥策略、授权、多区域密钥、证书签发与续期 | KMS 管理加密密钥与访问策略，支持对称与非对称密钥、自动轮换与跨账户授权；ACM 管理 TLS 证书的签发、验证与续期，为负载均衡、CloudFront 与 API Gateway 提供传输加密，二者共同构成数据与传输的加密体系。 | KMS 采用信封加密：生成数据密钥返回明文数据密钥与密文数据密钥，应用用明文密钥加密数据后丢弃明文，只保存密文密钥。密钥策略决定谁能使用与管理办法，授权可做临时细粒度委派。跨账户使用需密钥策略允许对方账户，并配合身份策略。CloudFront 的 ACM 证书必须位于弗吉尼亚北部区域。ACM 公有证书支持域名验证与自动续期，导入证书不自动续期。 | KMS、CMK、Envelope Encryption、GenerateDataKey、Key Policy、Grant、Multi-Region Key、ACM、DNS Validation、us-east-1 | 跨账户的 S3 数据需要由数据所有者控制密钥，应用账户只能解密不能管理密钥。 | 题干出现信封加密、数据密钥、跨账户密钥授权选 KMS；出现 TLS 证书自动续期选 ACM；CloudFront 证书报错先查是否在弗吉尼亚北部签发，再查密钥策略。 | KMS 管密钥与加密原语，ACM 管证书生命周期，二者都涉及加密但对象不同。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜有错/薄弱】已答 2 错 1 正确率 50.0%；未答 2。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 6：安全与合规 | 17% | 数据保护 | S3 数据保护与公开访问控制 | S3 Data Protection and Block Public Access | 阻止公共访问、对象所有权、桶策略、强制 TLS、默认加密、SSE-KMS 与桶密钥、版本控制、MFA 删除 | S3 是数据泄露的高发点，保护手段包括阻止公共访问、禁用 ACL 统一由桶策略授权、强制传输加密与服务端加密、版本控制防覆盖与误删。DevOps 场景的重点是把这些设置做成默认基线，并自动检测与修复偏离。 | 阻止公共访问可在账户级与桶级开启，新建桶默认开启；对象所有权设为桶所有者强制即禁用 ACL。桶策略对 aws:SecureTransport 为假的请求显式拒绝即可强制 TLS。新对象默认使用 SSE-S3 加密，需自管密钥时用 SSE-KMS，开启桶密钥可显著减少 KMS 请求费用。跨账户读取 SSE-KMS 对象需同时满足桶策略与密钥策略。MFA 删除保护版本删除。需要单租户硬件密钥时可用 CloudHSM 或 KMS 自定义密钥存储。 | S3 Block Public Access、Object Ownership、BucketOwnerEnforced、Bucket Policy、aws:SecureTransport、SSE-S3、SSE-KMS、DSSE-KMS、S3 Bucket Key、s3:x-amz-server-side-encryption、Versioning、MFA Delete、CloudHSM | 审计要求所有账户的桶禁止公开访问、只能通过 TLS 访问、对象必须用公司 KMS 密钥加密，同时控制 KMS 调用成本。 | 题干出现全账户禁止公开桶选账户级阻止公共访问；出现强制 HTTPS 选 aws:SecureTransport 拒绝条件；出现 SSE-KMS 请求量大、费用高选桶密钥；出现跨账户读取加密对象被拒先查 KMS 密钥策略；出现禁用 ACL 选对象所有权的桶所有者强制。 | 阻止公共访问是覆盖性的护栏，桶策略是具体授权；默认加密只作用于新写入对象，存量对象需重新复制才会改变加密方式。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜高频错误】已答 4 错 3 正确率 25.0%；未答 0。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 6：安全与合规 | 17% | 数据保护 | Macie 敏感数据发现 | Amazon Macie | 自动敏感数据发现、敏感数据发现作业、托管数据标识符、自定义数据标识符、允许列表、策略发现、多账户管理 | Amazon Macie 持续评估 S3 桶的安全与访问控制，并用机器学习与模式匹配在对象中识别个人信息、财务信息与凭证等敏感数据，帮助组织在大规模存储中找到敏感数据的位置，并据此调整保护措施。 | Macie 生成两类发现：策略发现反映桶被公开、未加密或共享到外部，敏感数据发现反映对象中的敏感内容。自动敏感数据发现按抽样持续评估全部桶并给出敏感度评分，发现作业可对指定桶一次性或定期全量扫描。自定义数据标识符用正则与关键字匹配业务格式。发现发送到 EventBridge 与 Security Hub。多账户可经 Organizations 委派管理员统一启用。 | Amazon Macie、Automated Sensitive Data Discovery、Sensitive Data Discovery Job、Managed Data Identifier、Custom Data Identifier、Allow List、Policy Finding、Sensitive Data Finding、Sensitivity Score、Delegated Administrator | 数据湖中有数千个 S3 桶，合规团队需要找出含有身份证号与银行卡号的对象，并在出现新发现时自动通知数据所有者。 | 题干出现在 S3 中识别个人身份信息、信用卡号等敏感数据选 Macie；出现业务特有编号格式选自定义数据标识符；出现发现后自动处理选 EventBridge 触发 Lambda；Macie 只扫描 S3，数据库与日志中的敏感数据需要其他方案。 | Macie 识别 S3 中的敏感数据，Inspector 扫描软件漏洞，GuardDuty 检测威胁行为，CloudWatch Logs 数据保护负责日志掩码。 | 中 |  | 未开始 | 【2026-12-28 练习复盘｜有错/薄弱】已答 2 错 1 正确率 50.0%；未答 2。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 6：安全与合规 | 17% | 合规治理 | 策略即代码与持续合规 | Policy as Code and Compliance | Config 规则、合规包、组织规则、自动补救、安全标准、预防性控制 | 策略即代码把合规要求写成可执行、可版本化的规则，持续评估资源配置。AWS Config 规则判断资源是否合规，Security Hub 聚合标准评分，服务控制策略在组织层阻止高风险操作。 | Config 托管规则覆盖常见场景，自定义规则用 Lambda 评估并返回结果；合规包把多条规则打包，组织规则可统一下发到成员账户。Config 支持自动补救，触发 Systems Manager Automation 文档。Security Hub 汇集 Config、GuardDuty、Inspector 等发现，按标准给出通过率。服务控制策略是组织层的权限护栏，只做拒绝不做授予，管理账户不受限。 | AWS Config、Managed Rule、Custom Rule、Conformance Pack、Organization Rule、Remediation、Security Hub、Security Standard、SCP | 企业要求所有账户的 EBS 卷必须加密，不合规时自动打标签并通知，必要时阻止创建未加密卷。 | 题干出现持续合规评估、自动补救选 Config 规则加补救；出现组织级阻止高风险操作选服务控制策略；出现多标准合规评分选 Security Hub；Config 只检测不阻断创建。 | Config 评估单个资源配置，Security Hub 聚合多来源发现并评分，服务控制策略是预防性控制。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜有错/薄弱】已答 5 错 2 正确率 60.0%；未答 7。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 6：安全与合规 | 17% | 合规治理 | Security Hub 多账户集中与自动化 | AWS Security Hub Multi-Account Automation | 委派管理员、集中配置、跨区域聚合、安全标准与控件、自动化规则、自定义操作、ASFF、自动化安全响应方案 | Security Hub 在多账户多区域环境中把 GuardDuty、Inspector、Macie、Config 与第三方工具的发现汇总到一个管理员账户，用安全标准持续评分，并通过自动化规则与 EventBridge 把发现转化为自动处置，是大规模安全控制的统一视图与自动化入口。 | 管理账户指定委派管理员，集中配置用配置策略统一决定各账户与区域启用哪些标准与控件，新账户自动纳入。跨区域聚合把各区域发现汇集到一个聚合区域。自动化规则在发现进入时按条件修改严重度、工作流状态或将其抑制。发现导入与自定义操作都会产生 EventBridge 事件，可触发 Lambda、Step Functions 或 SSM Automation 修复。官方另有自动化安全响应方案。发现统一采用 ASFF 格式。 | Delegated Administrator、Central Configuration、Configuration Policy、Cross-Region Aggregation、Security Standard、Control、Automation Rule、Custom Action、Security Hub Findings - Imported、ASFF、Automated Security Response on AWS | 两百个账户分布在四个区域，安全团队需要一个视图查看全部发现，并对公开 S3 桶类发现自动修复、对已知例外自动抑制。 | 题干出现多账户多区域统一安全视图选 Security Hub 委派管理员加跨区域聚合；出现新账户自动启用标准选集中配置；出现按条件自动降级或抑制发现选自动化规则；出现分析师一键触发修复选自定义操作加 EventBridge。 | Security Hub 负责汇总与评分，本身不检测威胁，检测由 GuardDuty、Inspector、Macie 等完成；自动化规则只改发现属性，修复要靠 EventBridge 下游。 | 高 | 2025 年 12 月 AWS 推出新版 Security Hub，原服务更名为 Security Hub CSPM 并继续提供；本行的标准、控件、自动化规则与 ASFF 均属 CSPM 能力，新版发现采用 OCSF 格式。 | 未开始 | 【2026-12-28 练习复盘｜有错/薄弱】已答 2 错 1 正确率 50.0%；未答 0。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 6：安全与合规 | 17% | 网络防护 | 安全组与网络 ACL 设计 | Security Groups and Network ACLs | 有状态与无状态、仅允许与允许拒绝、规则编号顺序、安全组引用、临时端口、网卡级与子网级、集中管理 | 安全组作用于网卡，是有状态的实例级防火墙，只能写允许规则；网络 ACL 作用于子网，是无状态的子网级过滤，支持允许与拒绝并按编号顺序匹配。两者叠加构成 VPC 内的纵深防御，设计与排错都是考纲明确要求的能力。 | 安全组有状态，入站放行后返回流量自动允许，可引用另一个安全组作为来源，实现按层授权且不受 IP 变化影响。网络 ACL 无状态，入站与出站要分别放行，返回流量走临时端口范围，漏放出站临时端口是常见故障；规则从小编号开始匹配，命中即停止，末尾默认拒绝。封禁特定 IP 只能用网络 ACL 或 WAF、Network Firewall，安全组无法写拒绝。Firewall Manager 可跨账户统一下发安全组策略。 | Security Group、Network ACL、Stateful、Stateless、Rule Number、Ephemeral Ports、Security Group Reference、Default Deny、VPC Flow Logs、AWS Firewall Manager | 应用层只允许负载均衡访问，数据库层只允许应用层访问，同时需要立即封禁一个正在扫描的外部 IP。 | 题干出现封禁特定 IP 选网络 ACL 拒绝规则而不是安全组；出现按层授权、实例 IP 经常变化选安全组引用安全组；出现入站已放行但连接仍超时，查网络 ACL 出站临时端口；出现多账户统一安全组基线选 Firewall Manager。 | 安全组有状态且只能允许，网络 ACL 无状态且可拒绝；规则顺序只对网络 ACL 有意义，安全组规则取并集。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜未覆盖新考点】本次未作答 2 题（几乎全未覆盖，已答题中未出现）：15,86。见 14_未覆盖新考点 / 15_新考点专项题。 |
| Domain 6：安全与合规 | 17% | 网络防护 | WAF、Shield 与 Network Firewall | AWS WAF, AWS Shield and AWS Network Firewall | Web ACL、托管规则组、基于速率的规则、WAF 日志、Shield 标准版与高级版、Network Firewall 规则组、检查 VPC、Firewall Manager | 三者分别覆盖不同层级的网络威胁：AWS WAF 在七层检查 HTTP 请求，防御注入、跨站脚本与恶意爬虫；Shield 防护 DDoS 攻击；Network Firewall 在 VPC 边界做有状态流量检查与域名过滤，组合使用实现纵深防御。 | WAF 的 Web ACL 可关联 CloudFront、ALB、API Gateway 等，规则包括托管规则组、IP 集合、地理匹配与基于速率的规则，日志目标名称需以 aws-waf-logs- 开头。Shield 标准版自动免费提供三四层防护，高级版增加 DDoS 响应团队支持、费用保护与更细的检测。Network Firewall 部署在专用防火墙子网，通过路由让流量经过防火墙端点，支持有状态规则组、兼容 Suricata 的规则与域名列表，常与 Transit Gateway 组成集中检查 VPC。Firewall Manager 可跨组织统一下发这些策略。 | AWS WAF、Web ACL、Managed Rule Group、Rate-Based Rule、IP Set、aws-waf-logs-、AWS Shield Standard、AWS Shield Advanced、Shield Response Team、AWS Network Firewall、Stateful Rule Group、Suricata、Inspection VPC、AWS Firewall Manager | 面向公网的 API 遭遇 SQL 注入与高频刷接口，同时要求 VPC 出站流量只能访问白名单域名。 | 题干出现 SQL 注入、跨站脚本、按 IP 频率限流选 WAF；出现大规模 DDoS 且需要专家支持与费用保护选 Shield Advanced；出现 VPC 出站域名过滤、深度包检查选 Network Firewall；出现全组织统一部署这些防护选 Firewall Manager；注意 WAF 不能关联 NLB。 | WAF 处理七层 HTTP 请求，Network Firewall 检查 VPC 进出流量，安全组与网络 ACL 只按端口与地址过滤。 | 中 |  | 未开始 | 【2026-12-28 练习复盘｜有错/薄弱】已答 2 错 1 正确率 50.0%；未答 1。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 6：安全与合规 | 17% | 供应链安全 | 流水线供应链安全 | Pipeline Supply Chain Security | OIDC 联合、短期凭证、信任条件、制品签名、不可变仓库、依赖代理 | 流水线供应链安全要保证代码来源可信、构建环境隔离、制品不可篡改、部署凭证短期有效。用 OIDC 联合替代长期访问密钥，用制品签名与不可变仓库保证完整性，用最小权限角色限制爆炸半径。 | GitHub Actions 通过 OIDC 向 STS 请求代入角色，信任策略用令牌发行方并限制主体条件到具体仓库与分支，避免长期密钥泄露。CodePipeline 制品桶要开启版本控制与 KMS 加密，桶策略只允许流水线角色写入。制品签名可用 AWS Signer 或 cosign，部署前验证签名。CodeArtifact 做依赖代理与版本不可变，防止依赖投毒。 | OIDC Federation、AssumeRoleWithWebIdentity、sub Condition、Short-Lived Credentials、Artifact Signing、AWS Signer、Cosign、Immutable Artifact、Dependency Confusion | GitHub 上的构建需要部署到 AWS，安全团队禁止在仓库中保存长期访问密钥。 | 题干出现 GitHub 部署无长期密钥、OIDC 选 AssumeRoleWithWebIdentity；出现制品被篡改、部署前验证选签名与不可变仓库；信任策略要限制主体、受众与发行方条件。 | OIDC 联合解决身份认证与短期凭证，制品签名解决完整性，二者解决不同威胁。 | 高 |  | 未开始 |  |
| Domain 6：安全与合规 | 17% | 漏洞管理 | 漏洞扫描与 Inspector | Vulnerability Scanning | 镜像扫描、实例与函数扫描、持续评估、漏洞评分、抑制规则、发现集成 | 漏洞扫描发现镜像、实例与函数中的已知漏洞与配置弱点。Amazon Inspector 对 ECR 镜像、EC2 实例与 Lambda 函数做持续扫描，按严重度与可利用性排序，结果进入 Security Hub 与 EventBridge，并按优先级推动修复闭环。 | ECR 基础扫描只在推送时检查操作系统包，增强扫描由 Inspector 持续评估操作系统与编程语言依赖，并给出漏洞评分。EC2 扫描依赖 SSM Agent，评估网络可达性与软件漏洞。发现可配置抑制规则减少噪声，按严重度触发 EventBridge 通知或工单。修复仍靠重建镜像、Patch Manager 打补丁或升级依赖，Inspector 本身不打补丁。 | Amazon Inspector、ECR Enhanced Scanning、ECR Basic Scanning、Inspector Score、CVE、Network Reachability、Suppression Rule、Security Hub | 安全团队要求新镜像上线前阻断高危漏洞，运行中的实例出现新漏洞时要自动通知负责人。 | 题干出现镜像与实例漏洞持续扫描、漏洞严重度选 Inspector；出现推送时简单扫描选 ECR 基础扫描；问自动修复漏洞选重建镜像或用 Patch Manager；扫描结果进入 Security Hub。 | Inspector 找漏洞，GuardDuty 找威胁行为，Patch Manager 负责安装补丁，三者职责不同。 | 高 |  | 未开始 | 【2026-12-28 练习复盘｜有错/薄弱】已答 5 错 2 正确率 60.0%；未答 3。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |
| Domain 6：安全与合规 | 17% | 审计取证 | 审计与取证 | Audit and Forensics | 事件数据存储、SQL 查询、对象锁、日志验证、快照取证、证据链 | 审计与取证要保证日志完整、可查询、可证明未被篡改。CloudTrail Lake 提供基于 SQL 的长期事件查询，S3 保存原始日志并可用对象锁防删改，VPC 流日志与访问日志补全网络与应用证据。 | CloudTrail Lake 的事件数据存储可配置保留期，支持 SQL 查询与跨账户事件聚合，适合替代自建 Athena 表。S3 日志桶开启版本控制、对象锁与日志文件验证，配合 KMS 加密与桶策略限制删除。取证时先隔离实例并打 EBS 快照，再复制到取证账户分析，保留操作链与时间戳。VPC 流日志提供五元组与流量方向，S3 访问日志记录对象级请求。 | CloudTrail Lake、Event Data Store、SQL Query、S3 Object Lock、Log File Validation、EBS Snapshot、Chain of Custody、VPC Flow Logs、S3 Access Logs | 发生数据泄露后需要证明攻击者访问了哪些对象，且日志不能被内部人员删除。 | 题干出现长期 SQL 查询审计事件选 CloudTrail Lake；出现日志防篡改选对象锁加日志验证；取证先隔离与快照，再复制到独立账户分析，保留操作时间线。 | 审计关注记录与合规证明，取证关注证据保全与还原，事件数据存储偏查询，对象锁偏保全。 | 中 |  | 未开始 | 【2026-12-28 练习复盘｜未覆盖新考点】本次未作答 2 题（几乎全未覆盖，已答题中未出现）：60,320。见 14_未覆盖新考点 / 15_新考点专项题。 |
| Domain 6：安全与合规 | 17% | 补丁管理 | 补丁基线与 Patch Manager | Patch Management | 补丁基线、批准规则、补丁组、维护窗口、扫描与安装、合规报告 | 补丁管理按基线定义哪些补丁必须装、何时装，通过维护窗口批量执行，并持续报告合规状态与修复进度。Systems Manager Patch Manager 负责扫描与安装，State Manager 负责维持基线，Config 与 Security Hub 负责检查结果。 | 补丁基线按操作系统类型定义批准规则，可自动批准发布超过指定天数的补丁，也可显式批准或拒绝。补丁组用标签把实例分组，维护窗口定义执行时间与并发，运行补丁基线文档执行扫描或安装操作。执行依赖 SSM Agent 在线与实例角色权限。补丁后按需重启，合规结果可在合规中心查看，不合规可触发 Config 规则告警。 | Patch Baseline、Approval Rule、Patch Group、Maintenance Window、AWS-RunPatchBaseline、Scan、Install、Compliance、SSM Agent | 生产实例要求高危补丁在发布后七天内安装，且只能在周日凌晨批量重启。 | 题干出现补丁基线、维护窗口、批量安装补丁选 Patch Manager；实例未出现在补丁目标先查 SSM Agent 状态、标签与实例角色；只扫描不安装选扫描操作。 | Patch Manager 负责打补丁，Inspector 负责发现漏洞，State Manager 负责按计划维持关联状态。 | 中 |  | 未开始 | 【2026-12-28 练习复盘｜高频错误】已答 4 错 3 正确率 25.0%；未答 1。见 11_练习复盘总览 / 12_高频错误排名 / 13_错题清单。 |

## 07_服务对比

| 对比主题 | 核心区别 | 考试场景判断 |
|---|---|---|
| CodePipeline、CodeBuild 与 CodeDeploy | CodePipeline 负责阶段编排与状态流转，本身不构建也不部署；CodeBuild 执行 buildspec 中的编译与测试；CodeDeploy 把制品部署到 EC2、Lambda 或 ECS 并控制流量切换。 | 问如何把源码到上线串起来选 CodePipeline；问在哪跑单元测试选 CodeBuild；问如何分批停机或蓝绿切换选 CodeDeploy。 |
| 蓝绿、金丝雀、滚动与全量部署 | 全量一次性替换全部目标，最快但无缓冲；滚动按批次替换同一批资源；蓝绿新建整套环境后切流量，可整体回退；金丝雀先放少量流量验证再逐步放大。 | 看到两套环境与负载均衡切换选蓝绿；看到百分之十流量观察十分钟选金丝雀；看到按批次替换同一批实例选滚动；看到停机最短选全量。 |
| EC2 蓝绿与 Lambda 别名流量转移 | EC2 蓝绿依赖两个目标组与负载均衡器，切换的是注册目标；Lambda 用别名指向两个版本，按权重把百分比流量分给新版本，回退只需调整权重。 | 题干出现替换环境、目标组、负载均衡选 EC2 蓝绿；出现 Lambda 版本、别名、权重选 Lambda 金丝雀；问秒级回退优先选别名权重。 |
| Elastic Beanstalk 部署策略 | 一次性最快但会停机；滚动按批次更新，期间容量下降；滚动加额外批次先补一批实例保持满容量；不可变在临时组中启动全新实例，回滚只需删除新实例；流量拆分按百分比把流量导向新实例并评估；蓝绿是克隆环境后交换 URL。 | 要求发布期间容量不降选滚动加额外批次或不可变；要求回滚最快最安全选不可变或蓝绿；要求按百分比验证新版本选流量拆分；成本最低且可接受停机选一次性。 |
| CloudFormation、CDK 与 SAM | CloudFormation 是原生模板引擎；CDK 用编程语言生成 CloudFormation 模板；SAM 是面向无服务器应用的 CloudFormation 变换，提供函数、接口与事件的简写语法。 | 看到 JSON 或 YAML 模板与栈选 CloudFormation；看到 TypeScript 或 Python 定义基础设施选 CDK；看到无服务器应用模型与 sam deploy 选 SAM。 |
| 变更集与漂移检测 | 变更集在执行前预览模板更新会新增、修改、删除哪些资源；漂移检测对比栈的实际配置与模板声明，判断是否被带外修改。 | 问更新前看影响、是否有资源替换选变更集；问实际配置是否偏离模板选漂移检测；问自动修复漂移选 Config 补救。 |
| StackSets 与嵌套栈 | StackSets 把一个模板部署到多个账户与区域，管理跨账户栈实例；嵌套栈在单个栈内拆分模板，父栈引用子栈并传参。 | 看到多账户多区域统一部署、新账户自动补齐选 StackSets；看到模板过大需要拆分复用选嵌套栈。 |
| CreationPolicy、UpdatePolicy 与 DeletionPolicy | CreationPolicy 让资源在收到指定数量的成功信号后才算创建完成；UpdatePolicy 决定 Auto Scaling 组等资源在更新时滚动替换还是整体替换；DeletionPolicy 决定删除栈或资源时保留、快照还是删除。 | 要等应用安装完成再继续选 CreationPolicy 加 cfn-signal；模板更新 AMI 后要分批替换实例选 UpdatePolicy；删除栈时要保住数据库选 DeletionPolicy 设为快照或保留。 |
| Parameter Store 与 Secrets Manager | Parameter Store 适合层级化配置与普通参数，安全字符串可加密但不内置轮换；Secrets Manager 面向敏感凭证，内置轮换、版本阶段与跨区域复制。 | 看到自动轮换数据库密码、跨区域复制密钥选 Secrets Manager；看到功能开关、层级配置、成本敏感选 Parameter Store。 |
| AppConfig 与 Parameter Store | Parameter Store 是参数与密钥的存储，读取即生效，没有发布流程；AppConfig 在存储之上提供验证器、部署策略、烘焙时间与告警回滚，还可以直接引用 Parameter Store 作为配置来源。 | 看到功能开关、逐步推送配置、错误配置自动回滚选 AppConfig；看到简单参数读取、层级命名、成本优先选 Parameter Store。 |
| SSM Automation 与 Lambda 修复 | Automation 用文档编排多步骤运维流程，原生支持审批、并发与跨资源批量执行；Lambda 适合单步、事件驱动的自定义逻辑，复杂流程需自己写状态管理。 | 看到批量打补丁、多步骤运维、审批步骤选 Automation；看到事件触发调用接口做单步修复选 Lambda；需要长流程与人工回调选 Step Functions。 |
| EventBridge、SNS 与 SQS | EventBridge 按事件内容路由到多种目标并支持归档重放；SNS 是发布订阅广播，支持消息过滤；SQS 是拉取式队列，用于缓冲与解耦。 | 看到按事件字段匹配、跨账户事件总线选 EventBridge；看到一对多通知选 SNS；看到削峰、失败重试、死信队列选 SQS。 |
| Kinesis Data Streams 与 Data Firehose | Data Streams 按分片保存数据，支持多个消费者顺序读取与回放，需要自己编写消费逻辑；Firehose 全托管，按缓冲大小或时间把数据投递到 S3、OpenSearch、Redshift 等目标，可做转换但不支持回放。 | 看到自定义实时处理、多个消费者、需要回放选 Data Streams；看到零运维投递到 S3 或 OpenSearch、格式转换与压缩选 Firehose。 |
| CloudWatch 告警与复合告警 | 普通告警监控单个指标或指标数学表达式；复合告警把多个告警按与、或、非组合，只引用告警状态，不直接引用指标。 | 看到多个条件同时满足才通知、降低误报选复合告警；看到单指标阈值选普通告警；问告警风暴治理优先选复合告警。 |
| CloudTrail 与 AWS Config | CloudTrail 记录谁在何时调用了哪个接口；Config 记录资源配置及其变更历史，并按规则评估合规性。 | 看到操作审计、谁删了资源、接口调用记录选 CloudTrail；看到资源配置快照、合规评估、自动补救选 Config。 |
| X-Ray 与 Logs Insights | X-Ray 追踪一次请求跨服务的调用链，给出段级耗时与服务地图；Logs Insights 对日志做字段解析、过滤与聚合，不追踪调用关系。 | 看到跨服务延迟定位、哪一跳慢选 X-Ray；看到按状态码统计、日志关键字聚合选 Logs Insights。 |
| GuardDuty、Security Hub、Detective 与 Inspector | GuardDuty 检测威胁行为；Inspector 扫描漏洞；Security Hub 聚合多来源发现并按标准评分；Detective 用行为图调查实体关系。 | 看到恶意地址通信、异常登录选 GuardDuty；看到软件漏洞选 Inspector；看到多账户发现聚合选 Security Hub；看到调查攻击者关系选 Detective。 |
| ALB 与 NLB | ALB 工作在七层，支持路径与主机路由、长连接与 Web 应用防火墙；NLB 工作在四层，支持 TCP 与 UDP、超低延迟、静态 IP 与 PrivateLink。 | 看到 HTTP 路由、路径转发、Web 应用防火墙选 ALB；看到 TCP 或 UDP、固定 IP、极致性能选 NLB。 |
| Aurora Global Database 与 DynamoDB Global Tables | Aurora 全局数据库是主区域写入、只读副本跨区域复制的关系库方案；DynamoDB 全局表是多区域多活、任意区域可写、按最后写入者获胜解决冲突。 | 看到关系库跨区域容灾、低复制延迟选 Aurora 全局数据库；看到键值库多区域多活、任意区域写入选 DynamoDB 全局表。 |
| AWS Backup 与 Elastic Disaster Recovery | AWS Backup 按计划生成时间点恢复点，可跨区域跨账户复制并用保管库锁防删除，恢复需要从备份还原；Elastic Disaster Recovery 对整台服务器做持续块级复制，可快速启动恢复实例，RPO 与 RTO 更短但成本更高。 | 看到合规留存、防删除、按天备份选 AWS Backup；看到本地或跨区域服务器分钟级恢复、持续复制选 Elastic Disaster Recovery。 |
| OIDC 联合与长期访问密钥 | OIDC 联合让外部工作负载用短期令牌换取临时凭证，无需保存长期密钥；长期访问密钥永久有效，泄露后风险持续存在。 | 看到 GitHub Actions 部署 AWS、禁止长期密钥选 OIDC 加 AssumeRoleWithWebIdentity；看到密钥泄露处置选禁用并轮换，再改联合。 |
| 安全组与网络 ACL | 安全组作用于网卡，有状态，只能写允许规则，多条规则取并集；网络 ACL 作用于子网，无状态，可允许也可拒绝，按编号顺序匹配，返回流量需要单独放行。 | 看到封禁特定 IP 选网络 ACL；看到按层授权、引用其他安全组选安全组；看到入站已放行仍不通，查网络 ACL 出站临时端口。 |

## 08_基础概念

| 知识模块 | 概念/算法 | 功能/定义 | 公式/关联算法 | 考试关键点 |
|---|---|---|---|---|
| 持续交付 | 流水线阶段 | 从源码到上线的可重复路径，通常包含源、构建、测试、部署与验证阶段，每阶段有明确输入输出与失败处理。 | 源码提交 → 构建 → 测试 → 部署 → 验证 | 问端到端自动化选流水线；问某阶段职责按阶段拆分。 |
| 持续交付 | 不可变制品 | 构建一次、在多环境复用且内容不变的制品，用版本号或内容摘要标识，避免环境间重新构建造成差异。 | 制品标识 = 版本号 + 内容摘要 | 看到构建一次多处部署、制品可追溯选不可变制品。 |
| 版本控制 | Trunk-based 开发 | 开发者频繁向主干合并小改动，用短生命周期分支与特性开关隔离未完成功能，主干始终可发布。 | 短分支 + 频繁合并 + 特性开关 | 看到减少合并冲突、持续集成选主干开发。 |
| 基础设施即代码 | 声明式 IaC | 描述资源的期望最终状态，由工具计算差异并执行，重复执行结果一致。 | 期望状态 → 差异计算 → 收敛 | 看到模板描述最终状态、幂等选声明式；看到脚本写步骤选命令式。 |
| 基础设施即代码 | CloudFormation 依赖与内在函数 | Ref 返回参数值或资源物理标识，Fn::GetAtt 返回资源属性，DependsOn 声明显式依赖，Fn::Sub 做字符串插值。 | Ref、Fn::GetAtt、DependsOn、Fn::Sub、Fn::ImportValue | 看到循环依赖先查依赖声明与安全组互相引用。 |
| 基础设施即代码 | 变更集 | 执行更新前的预览，列出资源动作与替换标记，确认后再执行。 | 创建变更集 → 审阅变更 → 执行变更集 | 看到更新前预览影响选变更集；变更集不检测漂移。 |
| 基础设施即代码 | CreationPolicy 信号 | 资源创建后进入等待，直到在超时时间内收到指定数量的 cfn-signal 成功信号才标记为创建完成，否则创建失败并回滚。 | 成功信号数 ≥ Count 且未超过 Timeout → CREATE_COMPLETE | 看到栈等待超时失败，先查是否调用 cfn-signal 与实例能否访问 CloudFormation 端点。 |
| 部署策略 | 蓝绿部署 | 同时运行旧环境与新环境，验证通过后把流量整体切到新环境，旧环境保留以便快速回退。 | 两套环境 + 流量切换 + 保留旧版 | 看到两套环境、整体切换、快速回退选蓝绿。 |
| 部署策略 | 金丝雀发布 | 先把少量流量导向新版本，观察指标正常后逐步放大比例，异常时把权重调回零。 | 小流量 → 观察 → 逐步放量 → 全量或回退 | 看到百分之五或十流量先验证选金丝雀。 |
| 部署策略 | 不可变部署 | 每次发布都用新镜像或新实例替换旧资源，而不是在原服务器上修改，环境一致，回滚只需切回旧资源。 | 新镜像 → 新实例 → 健康检查 → 切换流量 → 下线旧实例 | 看到消除配置漂移、替换而非修改选不可变部署。 |
| 部署策略 | 最小健康百分比与最大百分比 | ECS 滚动更新时，最小健康百分比规定至少保留的运行任务比例，最大百分比规定最多可同时运行的任务比例。 | 期望数 × 最小健康百分比 ≤ 运行任务数 ≤ 期望数 × 最大百分比 | 看到发布期间容量不能下降，最小健康百分比设为 100；集群资源不足以多起任务时调低最小健康百分比。 |
| 弹性设计 | 目标跟踪扩缩 | 围绕一个指标维持目标值，由服务自动计算所需容量并调整，避免手动设阈值。 | 目标值 + 指标 → 自动调整容量 | 看到维持 CPU 百分之五十、自动算容量选目标跟踪。 |
| 弹性设计 | 跨可用区负载均衡 | 开启后负载均衡器各节点把流量均分给所有可用区的已注册目标；关闭时先按可用区均分，再在区内分配，目标数不均会造成倾斜。 | 开启：按全部目标均分；关闭：按可用区均分后区内均分 | 看到各可用区实例数不同导致部分实例过载，选开启跨可用区负载均衡。 |
| 解耦设计 | 幂等消费 | 同一消息被重复处理多次，结果与处理一次相同，通常用唯一键与条件写入实现。 | 唯一键 + 条件写入 + 去重表 | 看到至少一次投递、重复消息选幂等设计。 |
| 消息队列 | 可见性超时 | 消费者取走消息后，消息在超时内对其他消费者不可见；处理完成需显式删除，超时未删会重新可见。 | 接收 → 不可见 → 删除或超时重投 | 看到消息被重复消费先查可见性超时是否短于处理时长。 |
| 缓存 | 旁路缓存 | 读时先查缓存，未命中查数据库并回填；写时更新数据库并使缓存失效。 | 读：缓存 → 数据库 → 回填；写：数据库 → 失效 | 看到读多写少、缓存穿透选旁路缓存加过期抖动。 |
| 可观测性 | 黄金信号 | 延迟、流量、错误与饱和度四个指标，用于快速判断系统健康状态。 | 延迟、流量、错误、饱和度 | 看到监控四要素、服务健康总览选黄金信号。 |
| 可观测性 | SLI SLO 与错误预算 | 服务质量指标是测量值，服务等级目标是目标值，错误预算是允许的失败额度，等于一减目标值乘以总请求。 | 错误预算 = (1 - SLO) × 总请求数 | 看到稳定性目标与发布取舍选错误预算；燃烧率用于告警。 |
| 可观测性 | 异常检测带 | 异常检测模型根据历史规律给出的预期值区间，带宽由标准差倍数决定，指标越出区间即视为异常。 | 预期区间 = 模型预测值 ± N 个标准差 | 看到周期性指标、固定阈值误报多选异常检测；倍数越大越不敏感。 |
| 灾备 | RPO 与 RTO | 恢复点目标是可容忍的数据丢失时间，恢复时间目标是恢复服务所需时长，二者由备份频率与切换架构决定。 | RPO = 最大可接受数据丢失量；RTO = 最大可接受停机时长 | 看到最多丢多少数据选恢复点目标；看到多久必须恢复选恢复时间目标。 |
| 安全 | 最小权限与权限边界 | 最小权限只授予必要动作与资源；权限边界给角色设权限上限，本身不授予权限。 | 有效权限 = 身份策略 ∩ 权限边界 ∩ 服务控制策略 − 显式拒绝 | 看到限制角色最大权限选权限边界；看到组织级限制选服务控制策略。 |
| 多账户治理 | 落地区 | 按最佳实践预先搭建的多账户基础环境，包含管理账户、日志归档与审计账户、组织单元、身份中心与基线控制。 | 管理账户 + 安全组织单元（日志归档、审计）+ 业务组织单元 + 控制 + 身份中心 | 看到一键搭建多账户基线环境选 Control Tower 落地区；新账户入驻选账户工厂。 |

## 09_考试重点

| 考试领域 | 重点主题 | 需要掌握的知识 | 优先级 | 自测/易错提醒 | 学习状态 |
|---|---|---|---|---|---|
| Domain 1：SDLC 自动化 | CodePipeline 执行失败排错 | 按阶段定位：源阶段查连接器与分支，构建阶段查 buildspec 与日志，部署阶段查 CodeDeploy 与目标角色；再看制品桶与 KMS 权限、角色信任与动作超时。 | 高 | 先怀疑代码问题往往错，跨账户拒绝访问多在角色信任或 KMS 密钥策略。 | 未开始 |
| Domain 1：SDLC 自动化 | CodeBuild 构建失败排错 | 看 buildspec 阶段日志与退出码；依赖拉取失败查 CodeArtifact 令牌与网络出口；Docker 构建失败查特权模式；缓存未命中查缓存配置与路径。 | 高 | 构建超时先查超时配置与 VPC 配置，不是直接加内存。 | 未开始 |
| Domain 1：SDLC 自动化 | CodeDeploy 部署失败排错 | 查部署组目标是否匹配标签、CodeDeploy Agent 是否在线、实例角色能否读制品桶；钩子失败看实例上的部署日志；健康检查失败查路径与端口。 | 高 | 验证服务钩子失败通常是应用没起来，不是 CodeDeploy 自身故障。 | 未开始 |
| Domain 1：SDLC 自动化 | 蓝绿与金丝雀流量切换判断 | 蓝绿靠两个目标组与监听器切换，金丝雀靠别名权重或阶段百分比；回滚要把权重调回零或切回旧目标组；可用 CloudWatch 告警触发自动回滚。 | 高 | 金丝雀回退不是重新部署，而是调权重；蓝绿回退要保留旧环境。 | 未开始 |
| Domain 1：SDLC 自动化 | 跨账户流水线与审批门禁 | 工具账户流水线用目标账户角色部署；制品桶与 KMS 密钥策略要双向授权；人工审批动作发 SNS，审批人需提交审批结果权限，可设超时拒绝。 | 高 | 只给流水线角色加权限不够，目标账户信任策略必须显式允许。 | 未开始 |
| Domain 1：SDLC 自动化 | ECR 镜像拉取失败 | 先查仓库策略是否允许目标账户或角色，再查执行角色是否有获取令牌与拉取权限，最后查 VPC 端点、NAT 与区域是否匹配。 | 中 | 镜像存在但拉取失败，多半是跨账户仓库策略或加密镜像的密钥权限。 | 未开始 |
| Domain 1：SDLC 自动化 | Lambda 渐进发布与自动回滚 | SAM 中设置 AutoPublishAlias 与 DeploymentPreference，选择 Canary 或 Linear 类型并绑定 CloudWatch 告警；PreTraffic 钩子先跑验证函数；回滚由 CodeDeploy 把别名权重调回旧版本。 | 高 | 调用方指向 $LATEST 无法灰度；验证函数不回调 CodeDeploy 会让部署超时失败。 | 未开始 |
| Domain 2：配置管理与基础设施即代码 | CloudFormation 更新失败与回滚 | 看事件列表定位第一个失败资源；更新回滚失败时用继续回滚并指定跳过资源；资源替换导致数据丢失要提前用保留策略或快照。 | 高 | 回滚失败不是重新建栈，先尝试继续回滚，避免栈卡死。 | 未开始 |
| Domain 2：配置管理与基础设施即代码 | StackSets 多账户部署失败 | 查目标账户角色信任、组织单元范围、区域是否启用、并发与容错设置；服务管理权限依赖 Organizations 集成；失败栈实例可单独重试。 | 高 | 新账户没部署，先看自动部署是否开启，不是模板问题。 | 未开始 |
| Domain 2：配置管理与基础设施即代码 | CDK Pipelines 与引导 | 确认工具账户与目标账户都已引导，目标账户信任工具账户；资产走 S3 与 ECR，跨账户要发布权限；流水线定义变化会自变更。 | 高 | 本地部署成功但流水线失败，多为引导版本或信任关系不一致。 | 未开始 |
| Domain 2：配置管理与基础设施即代码 | 配置漂移与自动补救 | 漂移检测只报告不修复；持续合规用 Config 规则，自动修复用补救关联 Systems Manager Automation；漂移修复可重新部署模板或导入资源。 | 高 | 把漂移检测当成自动修复是常见错误。 | 未开始 |
| Domain 2：配置管理与基础设施即代码 | cfn-signal 超时与 UpdatePolicy 滚动更新 | CreationPolicy 或 WaitOnResourceSignals 等待超时，先查用户数据是否执行 cfn-init 与 cfn-signal、实例能否访问 CloudFormation 端点、Count 是否与实例数一致；滚动更新用 MinInstancesInService 保证在役容量。 | 高 | 私有子网没有 NAT 或接口端点时信号发不出去，栈超时回滚看起来像应用问题。 | 未开始 |
| Domain 3：弹性云方案 | Auto Scaling 不扩容 | 查最大容量、冷却期、目标值、指标是否上报、子网 IP 是否耗尽、启动模板镜像与实例类型是否可用、负载均衡健康检查是否通过。 | 高 | 实例启动即被终止，多半是健康检查未通过或用户数据脚本失败。 | 未开始 |
| Domain 3：弹性云方案 | Lambda 并发与限流 | 区分预留并发与预置并发；限流报请求过多异常先查账户配额与函数预留；异步调用重试两次后进死信队列；预置并发用 Application Auto Scaling 调整。 | 高 | 预留并发设满会挤占共享池，导致其他函数限流。 | 未开始 |
| Domain 3：弹性云方案 | SQS 积压与死信 | 看可见消息数与最旧消息年龄；扩消费者或加批处理；处理失败查可见性超时、最大接收次数与死信队列；FIFO 查消息组是否热点。 | 高 | 只加消费者不看下游瓶颈，会把压力转给数据库。 | 未开始 |
| Domain 3：弹性云方案 | 多区域故障切换 | 确认 Route 53 健康检查与故障转移记录、数据复制延迟、应用配置指向、证书与配额；演练用故障注入服务；切回要防止数据回滚冲突。 | 高 | DNS 切换成功不代表可用，数据复制方向与写入端点要先确认。 | 未开始 |
| Domain 3：弹性云方案 | 跨区域跨账户备份与恢复 | AWS Backup 规则加复制动作把恢复点复制到灾备账户与区域；跨账户需在组织中启用并授权目标保管库；合规模式保管库锁防删除；用恢复测试定期验证可恢复性。 | 高 | S3 复制与 DynamoDB 全局表会同步误删与被加密的数据，不能替代时间点备份。 | 未开始 |
| Domain 4：监控与日志 | CloudWatch 告警不触发 | 查指标命名空间与维度是否匹配、周期与评估周期数、触发所需数据点数、缺失数据处理；看告警历史与状态原因；复合告警查子告警状态。 | 高 | 维度多一个少一个就是另一条指标，告警自然不会触发。 | 未开始 |
| Domain 4：监控与日志 | CloudTrail 日志缺失 | 确认跟踪覆盖所有区域、数据事件是否开启、S3 桶策略与 KMS 权限、组织跟踪是否覆盖成员账户；事件历史只有九十天。 | 高 | S3 对象级操作默认不记录，必须显式开启数据事件。 | 未开始 |
| Domain 4：监控与日志 | X-Ray 追踪断链 | 查 SDK 是否启用、采样规则是否命中、追踪头是否跨服务传播、采集器是否正常、角色是否有写入权限；看服务地图缺口。 | 中 | 没有追踪不一定是采样率低，先确认埋点与权限。 | 未开始 |
| Domain 4：监控与日志 | 日志成本与保留 | 按合规设保留期，冷数据导出 S3 转列式格式并分区，用 Athena 按需查；高基数自定义指标与指标过滤器会推高费用。 | 中 | 把日志永久保留在 CloudWatch 是最常见的成本浪费。 | 未开始 |
| Domain 4：监控与日志 | 内存与磁盘指标缺失 | 内存与磁盘空间不在 EC2 默认指标中，需要安装 CloudWatch 代理；配置存放在 Parameter Store 并用 Systems Manager 批量下发；实例角色附加代理策略；Lambda 业务指标用嵌入式指标格式。 | 高 | 开启详细监控只把频率提高到一分钟，并不会出现内存指标。 | 未开始 |
| Domain 5：事件与事故响应 | EventBridge 规则不触发 | 查事件总线是否正确、事件模式字段名与大小写、来源与详情类型是否匹配、目标角色权限与死信队列；跨账户查总线资源策略。 | 高 | 模式写对但字段层级错，事件不会匹配。 | 未开始 |
| Domain 5：事件与事故响应 | 安全发现自动响应 | GuardDuty 发现经 EventBridge 触发 Lambda；隔离实例改安全组、打隔离标签、禁密钥、留快照；Security Hub 聚合多账户发现；Detective 做调查。 | 高 | 直接终止实例会破坏证据，应先隔离与快照。 | 未开始 |
| Domain 5：事件与事故响应 | 事故运行手册与 OpsCenter | 用运维事项跟踪工作，Incident Manager 管分级与升级；运行手册固化诊断与修复步骤；时间线与复盘行动项要闭环。 | 中 | OpsCenter 不是事故战情室，别与 Incident Manager 混用。 | 未开始 |
| Domain 5：事件与事故响应 | AWS Health 与凭证泄露自动响应 | Health 事件经 EventBridge 触发自动化；AWS_RISK_CREDENTIALS_EXPOSED 事件可触发 Step Functions 删除密钥、查询 CloudTrail 近期调用并通知安全团队；组织视图汇总全组织事件；Health API 需要商业版及以上支持计划。 | 高 | 只删除泄露的密钥而不查 CloudTrail，会漏掉攻击者已经创建的用户、角色或资源。 | 未开始 |
| Domain 6：安全与合规 | IAM 拒绝访问排错 | 按服务控制策略、资源策略、身份策略、权限边界、会话策略顺序查；看 CloudTrail 错误码与事件源；注意传递角色与 KMS 密钥策略。 | 高 | 身份策略允许仍可能被服务控制策略或权限边界拒绝。 | 未开始 |
| Domain 6：安全与合规 | Secrets 轮换失败 | 查轮换 Lambda 日志、数据库连通性与安全组、KMS 权限、密钥标识、轮换窗口；看待定版本是否残留；多用户轮换查两个用户状态。 | 高 | 轮换失败后应用可能仍用旧密码，先确认当前版本指向。 | 未开始 |
| Domain 6：安全与合规 | 策略即代码与合规修复 | Config 规则评估资源，合规包批量下发，组织规则覆盖成员账户；自动修复用 Systems Manager Automation；Security Hub 汇总标准评分；服务控制策略做预防。 | 高 | Config 规则只检测，不自动修复，必须配补救动作。 | 未开始 |
| Domain 6：安全与合规 | 多账户人员访问与外部访问发现 | 人员登录用 Identity Center 连接外部 IdP，SAML 认证加 SCIM 同步，权限集分配到账户；调整权限改权限集；用 Access Analyzer 持续发现可被外部访问的资源与未使用权限。 | 高 | 为每个账户建 IAM 用户或共享长期密钥是错误选项；手工改 AWSReservedSSO 角色会被覆盖。 | 未开始 |

## 10_范围与资料

| 资料类别 | 资料名称/说明 | 官方链接 | 用途/备注 |
|---|---|---|---|
| 官方认证 | AWS Certified DevOps Engineer – Professional 官方页面 | https://aws.amazon.com/certification/certified-devops-engineer-professional/ | 确认考试版本、六大领域权重、报名与预约信息。 |
| 流水线文档 | CodePipeline 用户指南 | https://docs.aws.amazon.com/codepipeline/latest/userguide/welcome.html | 阶段、动作、跨账户、审批与排错细节以本文档为准。 |
| 基础设施即代码 | AWS CDK v2 开发者指南 | https://docs.aws.amazon.com/cdk/v2/guide/home.html | 构造、引导、CDK Pipelines 与跨账户部署。 |
| 运维卓越 | Well-Architected 运维卓越支柱 | https://docs.aws.amazon.com/wellarchitected/latest/operational-excellence-pillar/welcome.html | 运行手册、事件响应、发布管理与持续改进。 |
| DevOps 资源 | AWS DevOps 官方资源页 | https://aws.amazon.com/devops/ | DevOps 实践、工具链与参考架构全景。 |
| CloudFormation | CloudFormation 用户指南 | https://docs.aws.amazon.com/cloudformation/ | 模板、StackSets、变更集、漂移检测与回滚。 |
| 考试范围说明 | 考试范围说明 |  | 本知识库覆盖 DOP-C02 六大领域；服务与功能会演进，以官方考试指南和文档为准。 |

## 11_易混服务对比

| Systems Manager / AWS Config / SCP / CloudFormation 对比与决策 |  |  |  |  |
|---|---|---|---|---|
| 记忆抓手：SCP 管“准不准做”；CloudFormation 管“按模板做出来”；AWS Config 管“做出来合不合规”；Systems Manager 管“到机器上把事做了”。 |  |  |  |  |
| 维度 | AWS Systems Manager | AWS Config | SCP | AWS CloudFormation |
| 一句话 | 机器与节点的运维工具箱 | 资源配置的行车记录仪 + 体检报告 | 组织的权限总闸 / 上限 | 基础设施声明式模板部署器 |
| 解决什么问题 | 在 EC2 / on-prem / IoT 节点上执行命令、打补丁、维持配置、收集清单、开 shell | 持续记录资源配置与历史，评估合规规则/合规包，发现问题后可触发修复 | 限制 Organizations 成员账户 IAM 主体最高能做什么（区域/加密/动作/服务） | 用模板创建/更新/删除资源；可预览变更、跨账户跨区域部署、审批产品目录 |
| 核心对象 | Managed node、SSM document、Association、Patch baseline、Parameter | Configuration item、Config rule、Conformance pack、Aggregator | root / OU / member account 的 SCP | Template、Stack、Change Set、StackSet、Product（Service Catalog） |
| 触发时机 | 手动、State Manager 计划、Maintenance Window、EventBridge、Config remediation | 配置变更触发或周期触发；事件发 EventBridge | 每次 API 调用时由 IAM/Organizations 评估 | 手动/API/CodePipeline 触发；StackSets 自动部署新账户 |
| 是否阻止操作 | 否 | 否（检测发生在资源出现后） | 是（直接 AccessDenied） | 仅 CloudFormation Hooks/Guard 在部署前拦截（仅 CFN/Cloud Control 路径） |
| 是否修改资源 | 会（Run Command/Patch Manager/Automation/State Manager 实际执行） | 自身不改，remediation 调 SSM Automation 才改 | 否（只挡 API） | 会（创建/更新/删除栈内资源） |
| 作用范围 | 单账户为主（可编排跨账户/跨区域自动化） | 账户+区域；组织规则/合规包/聚合器跨账户 | Organizations root / OU / 成员账户；管理账户不受限 | 单账户单区域；StackSets 跨账户跨区域；Service Catalog 组织共享 |
| 关键能力 | Run Command、Session Manager、Patch Manager、State Manager、Automation、Inventory、Hybrid Activations、Maintenance Windows、Parameter Store | Configuration Recorder、Managed/Custom Rule、Organization Rule、Conformance Pack、Aggregator、Remediation、7 年配置历史 | Allow/Deny 上限、显式 Deny 优先、每层交集、region condition、保护资源、allow-list | Change Set、Stack Policy、DeletionPolicy、cfn-init/cfn-hup/cfn-signal、UpdatePolicy/CreationPolicy、Custom Resource、Macro、Module、StackSets、Hooks、drift detection |
| 它不做什么 | 不做资源配置合规评估；不阻止 API；不是 IaC；Parameter Store 无自动轮换 | 不阻止创建；不记录 API 调用者（CloudTrail）；不能自动 attach WAF（Firewall Manager） | 不授予权限；不能挂 IAM user/group/role；不管管理账户；不是合规报告/修复工具 | 不管控制台/CLI 手工创建；不自动持续修复漂移；不替代权限控制 |
| 典型题干关键词 | patch baseline, Run Command, State Manager, Automation runbook, Hybrid Activation, Inventory, Maintenance Window | configuration history, compliance, Config rule, conformance pack, organization rule, aggregator, remediation, retain 7 years | Organizations, OU, guardrail, deny, region restriction, prevent modification/deletion, allow-list SCP | template, stack, change set, StackSets, service-managed, cfn-init/hup/signal, WaitOnResourceSignals, Hooks, custom resource, drift |
| 本次错题 | Q4 Q47 Q118 Q333 Q470 Q434 | Q4 Q52 Q66 Q133 Q228 Q308 Q470（Q8/Q76/Q447 是反例） | Q26 Q66 Q174 Q184 Q186 Q190 Q221 Q356 Q391 | Q58 Q61 Q80 Q112 Q159 Q196 Q235 Q382 Q447（Q133/Q76 是反例） |
| 高频错误 | 用 Run Command/Session Manager 调度补丁；用 SSM 替代 Config；Inventory 当配置历史 | 用 Config 规则阻止创建；Config 自动 attach WAF；自定义规则 Lambda 忘 resource policy | Allow 挂错层级；挂管理账户/IAM 主体；permissions boundary 当 SCP；用权限边界撤销资源策略访问 | UserData 改动以为会重跑；drift detection 当实时合规修复；StackPolicy 当权限控制 |
| 题干关键词 → 服务决策表 |  |  |  |  |
| 题干关键词 | 首选服务/动作 | 常见错选 | 原因 | 关联错题 |
| restrict Regions / prevent deletion / only approved services | SCP（+ CloudTrail/Logs 告警） | Config、IAM boundary、Control Tower | SCP 是组织级 API 护栏；管理账户不受限 | Q174 Q184 Q186 |
| all S3 PutObject must use KMS encryption | SCP Deny s3:PutObject + 条件 s3:x-amz-server-side-encryption | Config conformance pack、EventBridge 告警 | Config 只能检测/通知；SCP 预防 | Q356 |
| protect baseline CloudTrail/Config from account admins | CloudFormation StackSets + SCP | 仅 Control Tower、仅 stack policy | StackSets 下发基线，SCP 防改删 | Q66 |
| approved EC2 instance types through CloudFormation stacks | CloudFormation Guard Hook | Config desired-instance-type、SCP（除非 API 层） | Hooks 部署前拦截 CFN 资源；Config 事后 | Q447 |
| detect noncompliant resources + auto remediate | AWS Config rules + SSM Automation remediation | CloudTrail+Athena、CFN drift、Lambda 定时扫描 | Config 检测，remediation 调 SSM Automation | Q4 Q308 Q133 |
| custom Config rule Lambda fails to run | Lambda resource policy allow Config invoke | Lambda execution role、SNS policy | Config 需要 invoke 权限才能调用 Lambda | Q228 |
| patch EC2 + on-prem during maintenance window | SSM Patch Manager + Hybrid Activation + Maintenance Window | Lambda 每小时、IAM access key、Inspector | 混合节点用 activation + service role；窗口调度打补丁 | Q47 Q118 Q333 |
| catalog installed apps + 7-year history | SSM Inventory + AWS Config | 仅 Inventory、仅 Config | Inventory 采集，Config 保留配置历史 7 年 | Q470 |
| encrypt new S3 bucket at creation AES-256 | IAM/SCP deny CreateBucket unless condition | Config remediation、Lambda 定时扫描 | 检测修复无法保证创建瞬间加密 | Q76 |
| stack deletion hangs because S3 not empty | Custom resource Lambda on Delete empties bucket | DeletionPolicy Empty、WebsiteConfiguration | 自定义资源必须回传 Delete 响应 | Q235 |
| stack UPDATE_COMPLETE but UserData failed | cfn-signal + WaitOnResourceSignals | ALB alarm alone、ASG lifecycle hook alone | UpdatePolicy 让栈等待实例信号 | Q112 |
| changed UserData, running EC2 not updated | cfn-init/cfn-hup 或 SSM State Manager association | 重建栈、只改 launch template 不更新实例 | UserData 只在首次启动执行 | Q80 Q196 |
| cross-account CodePipeline CFN action AccessDenied | Customer managed KMS key + target roles + bucket policy | 只给 SCP、改 aws/s3 托管 key 策略 | aws/s3 托管 key 不能改 key policy 跨账户 | Q121 |
| artifact built in B, next Build in C fails, pipeline in A | 在 A 增加中转动作重新发布 artifact | 只给 C 的 CodeBuild 加权限 | 制品不能直接从 B 经 A 到 C | Q464 |
| S3 CRR + existing objects + failover 15 min | CRR + RTC + S3 Batch Operations + MRAP + SubmitMultiRegionAccessPointRoutes | Transfer Acceleration、Route 53 ARC、AWS Batch | 复制规则默认只复制新对象；MRAP 全局端点 | Q272 Q219 Q404 |
| File Gateway doesn’t see objects written directly to S3 | Lambda 定时调用 RefreshCache | S3 SRR、Transfer SFTP | File Gateway 缓存需刷新 | Q35 |
| S3 access pattern / org top users | S3 server access logging→Athena；CloudTrail org trail→Athena | Storage Lens、IAM Access Analyzer、QuickSight alone | 日志落 S3 后 Athena SQL | Q60 Q320 |
| Lambda not triggered by S3 event | Lambda resource policy allow S3 invoke | 执行角色 S3 权限、bucket policy alone | S3 需要调用 Lambda 的 resource policy | Q302 |
| EC2 memory utilization alarm | CloudWatch agent 自定义指标 + alarm | 默认 CloudWatch 指标、target group 间隔 | 内存/磁盘默认不采集 | Q157 |
| WAF sudden blocked traffic changes | Logs metric filter + CloudWatch anomaly detection | 静态阈值 alarm、Logs Insights anomaly alone | custom metric + ML 基线 | Q349 |
| VPC flow logs anomaly (managed ML) | Logs→Firehose→S3→Lookout for Metrics | 自写 Lambda、Kinesis Analytics SQL | 托管异常检测 | Q146 |
| ECS Fargate JVM thread metric port 9404 | CloudWatch agent sidecar + alarm/step scaling 或 ADOT→AMP | log metric filter、VPC endpoint | sidecar scrape 指标 | Q282 |
| EKS Pod Identity setup | EKS Auth API 可达 + Pod Identity Agent add-on | OIDC provider（IRSA）、STS endpoint | Pod Identity 不是 IRSA | Q319 |
| EKS node fails join cluster | 检查 VPC 子网与 172.17.0.0/16 重叠 | 更新 kubeconfig、OIDC | EKS 默认 Pod CIDR 冲突 | Q396 |
| Lambda Aurora connection quota / CPU / S3 prefix | RDS Proxy + 提高 Lambda 内存 + 分散 S3 前缀 | read replica alone、API Gateway、NLB | 连接池 + CPU随内存 + 前缀吞吐 | Q465 Q211 |
| SQS Lambda duplicate processing | ReportBatchItemFailures | batch size=1、visibility timeout | 部分批失败只重试失败消息 | Q168 |
| GuardDuty crypto mining terminate EC2 | GuardDuty finding→EventBridge→Lambda | Security Hub 检测、VPC Flow/Athena | GuardDuty 检测威胁 | Q480 |
| EC2 hardware failure preserve EBS | StatusCheckFailed_System alarm→EC2 recover action | ASG lifecycle、NetworkOut alarm | EC2 recover 保留实例/EBS | Q414 |
| Secrets auto rotate 60 days via Parameter Store | Secrets Manager rotation + Parameter Store reserved path | Parameter Store auto rotation、自行 Lambda | Parameter Store 无自动轮换 | Q433 |

## 12_AWS设计背景与文档索引

| 知其所以然：AWS 设计背景与官方文档索引 |  |  |  |  |
|---|---|---|---|---|
| 主题 / 服务 | 设计动机：为什么这样设计 | 因此形成的设计约束 / 考试行为 | 本次错题映射 | AWS 官方文档（已验证） |
| AWS Organizations SCP | 数百账户无法逐账户维护 IAM 护栏，需要一个不可被成员账户绕过的组织级权限上限。SCP 只限权不授权；求值从 root 到账户每层 Allow 求交集；显式 Deny 优先；管理账户不受限以免锁死；只能挂 root/OU/account。 | allow-list 需移除 FullAWSAccess；子 OU 已拒 EC2 时再加 SCP 不能扩大交集；保护具体资源用 Deny+条件；不能挂 IAM 用户/组/角色；权限边界只限被附加实体。 | Q26 Q66 Q174 Q184 Q186 Q190 Q221 Q356 Q391 | https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps_evaluation.html |
| AWS Config | 审计要回答资源配置历史、关系、是否合规；合规规则常需历史与跨资源关系，不适合放进创建请求同步路径。因此异步记录配置项与历史，规则评估，结果发 EventBridge/SNS；修复交给 SSM Automation（职责分离）。 | 检测在资源出现后发生，不阻止创建；自身不改资源，remediation 调用 SSM Automation；自定义规则 Lambda 需 resource policy 允许 Config invoke；聚合器/合规包做组织级视图；配置历史可长期保留（7 年）。 | Q4 Q52 Q66 Q133 Q228 Q308 Q470；反例 Q76 Q447 | https://docs.aws.amazon.com/config/latest/developerguide/WhatIsConfig.html |
| AWS Systems Manager | 节点可能在私网/on-prem/edge，不能开放入站端口；Agent 主动出站轮询 SSM 服务端点。身份用 instance profile 或 Hybrid Activation+service role，不用长期 access key。补丁分“基线（打什么）”和“维护窗口（何时打）”。 | Run Command 一次性、State Manager 持续维持关联、Automation 多步 runbook、Inventory 采集清单、Patch Manager 扫描/安装补丁；一个 custom baseline 可含默认 OS+自定义仓库，运行时 BaselineOverride；Parameter Store 无自动轮换。 | Q4 Q47 Q118 Q333 Q470 | https://docs.aws.amazon.com/systems-manager/latest/userguide/what-is-systems-manager.html |
| CloudFormation | 声明式模板+栈状态机管理依赖与回滚；控制面看不到实例内 UserData 结果，需要 cfn-init/cfn-hup + cfn-signal + CreationPolicy/UpdatePolicy 等信号；Hooks 在 provider 调用前校验；drift detection 只读对比。 | UserData 仅首次启动执行；无 WaitOnResourceSignals 时栈可能 UPDATE_COMPLETE 但应用失败；StackSets service-managed 借助 Organizations 自动部署现有/未来账户；Hooks 只拦 CFN/Cloud Control 路径；StackPolicy 不是 IAM 权限。 | Q58 Q61 Q80 Q112 Q159 Q196 Q235 Q382 Q447；反例 Q133 | https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-attribute-updatepolicy.html |
| CodePipeline / CodeBuild / CodeDeploy | 编排与执行分离：Pipeline 管阶段/动作与状态；Build 负责构建/测试；Deploy 负责实例/ECS 生命周期钩子与流量切换。执行模式为并发执行定义冲突策略；部署配置/告警回滚限制爆炸半径。 | 相同 runOrder 并行；PR 用 PARALLEL，主分支 QUEUED；SUPERSEDED 会取消旧执行；CodeDeploy 标签组内 OR、组间 AND；ASG 发布中扩容拿上次成功修订；蓝绿整批切换用 ALB target group。 | Q46 Q77 Q83 Q94 Q152 Q155 Q204 Q276 Q293 Q397 Q410 | https://docs.aws.amazon.com/codepipeline/latest/userguide/pipelines-execution-modes.html |
| CodeArtifact / ECR / Secrets Manager | 不同制品有不同生命周期：CodeArtifact 管包与公共源代理/缓存；ECR 管容器镜像层/扫描/复制/拉取缓存；S3 存通用流水线制品。密钥轮换需更新存储和数据库/服务，各服务步骤不同，所以 Secrets Manager 用 rotation Lambda（或托管轮换）。 | CodeArtifact domain 共享+团队 repo+upstream；repo policy + package origin controls；ECR pull-through cache 无公网缓存上游镜像；enhanced scanning 由 Inspector 驱动；Parameter Store 无自动轮换，可用保留路径引用 Secrets Manager。 | Q131 Q262 Q322 Q374 Q376 Q390 Q433 Q434 Q468 | https://docs.aws.amazon.com/AmazonECR/latest/userguide/pull-through-cache.html |
| S3 复制 / RTC / MRAP / Batch Operations | 跨区域复制异步且需处理版本、删除标记、KMS、跨账户所有权，所以要求版本控制；实时复制规则默认只作用于新对象，避免新增规则意外复制海量历史；存量用 Batch Operations；RTC 提供 15 分钟 SLA；MRAP 用 Global Accelerator 全局端点与路由控制。 | 15 分钟内→RTC；全局故障切换→MRAP+SubmitMultiRegionAccessPointRoutes；存量/失败重试→S3 Batch Operations；S3 无 replication failed 事件通知；File Gateway 需 RefreshCache；Object Lambda 读取时变换。 | Q35 Q213 Q219 Q272 Q404 Q400 Q205 | https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication.html |
| CloudWatch / CloudTrail / EventBridge / Step Functions | Metric Streams 是持续推指标模型；Logs subscription filter 推日志；Synthetics 主动模拟业务旅程；Anomaly Detection 用历史基线适应正常波动；CloudTrail 记录 API 调用者；Logs data protection 对新增日志做可逆 mask；EventBridge DLQ 仅支持 SQS standard；Step Functions 状态机持久化多步骤、状态级重试。 | 按 namespace/metric 过滤指标流；Canary 失败触发部署回滚；WAF 阻塞流量异常用自定义 metric+anomaly detection；Custom widget 不替代 BI；S3 事件可 EventBridge 直接启动状态机；Standard 长时恰好一次/Express <=5min 至少一次。 | Q79 Q123 Q146 Q191 Q217 Q230 Q237 Q243 Q265 Q288 Q289 Q298 Q337 Q341 Q349 Q355 Q416 Q471 Q478 Q479 | https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Metric-Streams.html |
| EKS Pod Identity / IRSA / ECS / Lambda | Pod 需要 AWS 临时凭证；IRSA 每集群建 OIDC provider 跨团队复杂，Pod Identity 用 EKS Auth + 节点 Agent 发角色凭证、一个角色可复用多集群，需 Agent add-on 与 EKS Auth API 可达。ECS 健康检查宽限期避免启动慢被误判；Lambda 并发会耗尽 DB 连接用 RDS Proxy；SQS 批处理部分失败用 ReportBatchItemFailures。 | Pod Identity 不是 OIDC；EKS 子网避开 172.17.0.0/16；HPA 调副本、VPA 调 requests/limits、Cluster Autoscaler 调节点；ECS 新任务 ALB 失败先查 grace period；Lambda 内存同步提升 CPU；S3 分散前缀提吞吐。 | Q157 Q162 Q168 Q211 Q282 Q319 Q332 Q396 Q465 | https://docs.aws.amazon.com/eks/latest/userguide/pod-identities.html |
| 安全服务分工 | Access Analyzer 分析权限；GuardDuty 威胁检测；Inspector 漏洞扫描；Macie S3 敏感数据发现；Security Hub 聚合发现与标准评分；Firewall Manager 组织级下发 WAF/SG/NACL/DNS 策略；Config 配置合规；CloudTrail API 审计。 | Security Hub 是聚合层不是检测源；Firewall Manager 能自动给新 ALB/API GW attach WAF，Config 只能检测；GuardDuty finding→EventBridge 自动响应；Macie 排除 CloudTrail 日志桶控成本；Inspector 不是配置合规。 | Q8 Q52 Q133 Q169 Q170 Q186 Q238 Q239 Q270 Q312 Q480 | https://docs.aws.amazon.com/securityhub/latest/userguide/what-is-securityhub.html |
| 网络、SG/NACL、PrivateLink、容灾 | SG 实例级有状态只 Allow；NACL 子网级无状态按序 Allow/Deny；无公网访问 S3 用 gateway endpoint（路由表 prefix list）；重叠 CIDR 无法 VPC peering/TGW，PrivateLink 用 NLB+endpoint service+endpoint 提供私网连通；Aurora Global Database 异步跨区复制+手动 promote。 | NAT/EIP 提供公网路径不合规；PrivateLink 使用 endpoint DNS；Global Accelerator 单 endpoint group 不等于 Route 53 failover；Secrets 的 KMS key policy 需授权 service account role；AWS Backup 跨账户需目标 vault policy + 源 KMS key policy。 | Q15 Q86 Q239 Q255 Q266 Q271 | https://docs.aws.amazon.com/vpc/latest/privatelink/what-is-privatelink.html |
| • 详细文字版：复习强化/07_AWS设计背景与文档索引.md / .html（含全部官方文档链接与逐服务设计动机）。 |  |  |  |  |
| • 资料来源：AWS 官方文档（docs.aws.amazon.com），2026-12-28 验证链接可访问。 |  |  |  |  |
| • 使用建议：先理解设计动机，再用 06_错题选项逐项解析.md / 13_错题清单 复盘具体错题，避免只背选项。 |  |  |  |  |
| 安全与治理六件套：Trusted Advisor / Inspector / Macie / GuardDuty / Guardrail / CloudTrail |  |  |  |  |
| Trusted Advisor | 账户级最佳实践体检：成本/性能/安全/容错/服务配额/运营卓越。按账户汇总检查，不能靠单一服务 API 获得，所以用 Support API RefreshTrustedAdvisorCheck 刷新，EventBridge 事件自动通知。 | 不是 Config 配置历史、不是 GuardDuty 威胁检测、不是 AWS Health 服务公告。配额接近上限通知第三方：Q182。 | Q182 | https://docs.aws.amazon.com/awssupport/latest/user/trusted-advisor.html |
| Amazon Inspector | 托管漏洞扫描：EC2/ECR/Lambda 的 CVE/软件包/网络暴露。漏洞在软件包/镜像层持续变化，所以集成代理或镜像推送持续评估；ECR enhanced scanning 由 Inspector 驱动。 | 不是 Config 合规、不是 GuardDuty 运行时威胁、不是 Macie 数据发现。Q312、Q238；Q52 不选 Inspector。 | Q238 Q312 | https://docs.aws.amazon.com/inspector/latest/user/what-is-inspector.html |
| Amazon Macie | S3 敏感数据发现与分类：ML/模式匹配识别 PII/凭证/财务数据，并报告桶级安全发现。按扫描数据量计费，所以支持范围收窄、排除桶。 | 成本优化：排除 CloudTrail 日志桶、只扫 production tag/限定前缀（Q169）；不扫漏洞、不做 API 威胁检测、不替代 Config。 | Q169 | https://docs.aws.amazon.com/macie/latest/user/what-is-macie.html |
| Amazon GuardDuty | 托管威胁检测：基于 CloudTrail 管理事件、VPC Flow Logs、DNS、EKS 审计、S3 数据事件、Runtime Monitoring 做 ML/威胁情报；无需每台机器装代理。 | 只产生 finding 到 EventBridge/Security Hub，不阻止操作、不做配置历史、不替代 Inspector；挖矿自动响应：Q480。 | Q480 | https://docs.aws.amazon.com/guardduty/latest/ug/what-is-guardduty.html |
| Guardrail（护栏） | 不是单一产品；通常指 AWS Control Tower controls（旧称 guardrails），或组织级 SCP/Config 等护栏。预防性用 SCP（拒绝 API），检测性用 Config 规则，主动控制用 CFN Hooks/Guard。 | 限制 Region/强制加密/保护基线→SCP；配置合规检测→Config organization rule；CFN 部署前拦截→Hooks；Control Tower 还包括 landing zone/Account Factory。 | Q26 Q52 Q184 Q356 Q447 | https://docs.aws.amazon.com/controltower/latest/userguide/controls.html |
| AWS CloudTrail | API 调用审计：谁/何时/从哪/对什么资源做了什么。管理事件默认记录；数据事件（S3 对象/Lambda 调用）需开启且额外计费；组织跟踪集中投递到管理账户 S3/CloudWatch Logs。 | 不是资源配置状态（Config）、不做威胁检测（GuardDuty 消费它）、不阻止 API。S3 CLI 访问→org trail+S3 data events+Athena（Q289）；root 登录告警（Q230）。 | Q230 Q289 | https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-user-guide.html |
| Control Tower / EC2 Image Builder / 账户与 AssumeRole（补充） |  |  |  |  |
| AWS Control Tower | 多账户环境需要标准化 landing zone、账户工厂和持续护栏；手工搭每个账户的 CloudTrail/Config/Identity Center/KMS/OU 容易漏且难维护。Control Tower 用 Organizations + CloudTrail + Config + IAM Identity Center + CloudFormation/Service Catalog 组织基线，并提供 controls（旧称 guardrails）。 | 预防型 control=SCP，检测型=Config 规则，主动型=CloudFormation Hooks/Guard；Account Factory 创建账户；CfCT 自定义 OU 产品；AFT 用 Terraform 管理账户工厂；不替代 SSM 节点运维（Patch/Run Command）。Q163/Q19/Q382/Q66/Q447。 | Q19 Q66 Q163 Q382 Q447 | https://docs.aws.amazon.com/controltower/latest/userguide/what-is-control-tower.html |
| EC2 Image Builder | 应用/系统团队需要可重复构建、测试并分发标准基础镜像（Golden AMI 或 Docker 基础镜像），并周期性打补丁/应用安全基线，避免手工建镜像漂移。因此提供 image recipe（→AMI）、container recipe（→ECR Docker 镜像）、components、pipeline 和 distribution settings。 | AMI 用 image recipe；Docker 用 container recipe → ECR；可多区域/账户分发；与 CodeBuild 分工：CodeBuild 每次提交构建应用/镜像，Image Builder 周期维护标准基础镜像；Q250 用 container recipe 发布到 3 个 ECR；Image Builder 不部署 ECS 服务。 | Q250；Q84 类 AMI 题 | https://docs.aws.amazon.com/imagebuilder/latest/userguide/what-is-image-builder.html |
| 管理账户/服务账户/应用账户与 AssumeRole | AWS 账户是强隔离边界；企业用 Organizations 管理账户做组织/Billing/SCP 根/委派管理员，服务/共享服务账户放 CI/CD/制品/共享网络，应用账户承载业务。跨账户访问用角色临时凭证而不是长期 key：目标账户角色 trust policy 信任来源账户角色，调用方需 sts:AssumeRole，代入后按目标角色权限执行。 | trust policy 写在被代入角色账户；跨账户流水线四件套=目标角色 trust+权限、制品桶 policy、customer managed KMS key policy；CFN service role + iam:PassRole；管理账户不受 SCP 限制；Organizations CreateAccount 用管理账户受信角色；EKS Pod Identity/IRSA 与账户级 ServiceAccount 区分。 | Q29 Q61 Q121 Q125 Q247 Q391 Q464 Q319 Q298 | https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_common-scenarios_aws-accounts.html |

## 13_新考点专项题

| 【历史快照 2026-12-29】新考点专项练习（19 题，均来自本次未作答且已答题未覆盖的考点） |  |  |  |  |  |  |
|---|---|---|---|---|---|---|
| 建议先不看答案做一遍，再对照右侧速学要点。英文原文/完整选项可在 xexam 题库按题号搜索。 |  |  |  |  |  |  |
| 题号 | 领域 | 考点 | 题型 | 正确答案 | 题干与选项（中文） | 速学要点 |
| 156 | 01_SDLC自动化 | Git 分支策略与 Trunk-based 开发 | 单选 | A | 一家公司有一名开发人员为自动化部署流水线编写代码。该开发人员为每个项目将源代码存储在亚马逊 S3 存储桶中。该公司希望为团队增加更多开发人员，但担心代码冲突和工作丢失。该公司还希望构建一个测试环境，以便在代码库中代码发生更改时部署较新版本的代码进行测试，并允许开发人员自动将代码部署到这两个环境。<br>满足这些要求的最有效方法是什么？<br>A. 为每个项目创建一个 AWS CodeCommit 代码库，将主分支用于生产代码，并创建一个测试分支用于部署到测试环境的代码。使用功能分支开发新功能，并使用拉取请求将代码合并到测试分支和主分支。<br>B. 为每个项目创建另一个 S3 存储桶用于测试代码，并使用 AWS Lambda 函数在测试存储桶和生产存储桶之间推进代码变更。在所有存储桶上启用版本控制以防止代码冲突。<br>C. 为每个项目创建一个 AWS CodeCommit 代码库，并使用主分支存放生产环境和测试环境的代码，同时为每个环境设置不同的部署管道。使用功能分支开发新功能。<br>D. 在每个 S3 存储桶上启用版本控制和分支功能，将主分支用于生产代码，并为部署到测试环境的代码创建一个测试分支。要求开发人员在每个环境中使用相应的分支进行开发。 | CodeCommit：main 生产、testing 测试分支、feature 分支 + PR；S3 无 Git 分支；PR 流水线 PARALLEL，主分支 QUEUED（Q410）。 |
| 112 | 02_配置管理与IaC | UpdatePolicy 与 Auto Scaling 组更新 | 单选 | A | A DevOps engineer has implemented a CI/CD pipeline to deploy an AWS CloudFormation template that provisions a web application. The web application consists of an Application Load Balancer (ALB), a target group, a launch template that uses an Amazon Linux 2 AMI, an Auto Scaling group of Amazon EC2 instances, a security group, and an Amazon RDS for MySQL database. The launch template includes user data that specifies a script to install and start the application.<br>The initial deployment of the application was successful. The DevOps engineer made changes to update the version of the application with the user data. The CI/CD pipeline has deployed a new version of the template. However, the health checks on the ALB are now failing. The health checks have marked all targets as unhealthy.<br>During investigation, the DevOps engineer notices that the CloudFormation stack has a status of UPDATE_COMPLETE. However, when the DevOps engineer connects to one of the EC2 instances and checks /var/log/messages, the DevOps engineer notices that the Apache web server failed to start successfully because of a configuration error.<br>How can the DevOps engineer ensure that the CloudFormation deployment will fail if the user data fails to successfully finish running?<br>A. Use the cfn-signal helper script to signal success or failure to CloudFormation. Use the WaitOnResourceSignals update policy within the CloudFormation template. Set an appropriate timeout for the update policy.<br>B. Create an Amazon CloudWatch alarm for the UnhealthyHostCount metric. Include an appropriate alarm threshold for the target group. Create an Amazon Simple Notification Service (Amazon SNS) topic as the target to signal success or failure to CloudFormation.<br>C. Create a lifecycle hook on the Auto Scaling group by using the AWS::AutoScaling::LifecycleHook resource. Create an Amazon Simple Notification Service (Amazon SNS) topic as the target to signal success or failure to CloudFormation. Set an appropriate timeout on the lifecycle hook.<br>D. Use the Amazon CloudWatch agent to stream the cloud-init logs. Create a subscription filter that includes an AWS Lambda function with an appropriate invocation timeout. Configure the Lambda function to use the SignalResource API operation to signal success or failure to CloudFormation. | UserData 失败但栈 UPDATE_COMPLETE：cfn-signal 回传结果 + UpdatePolicy AutoScalingRollingUpdate/WaitOnResourceSignals + timeout；CloudWatch alarm/SNS/lifecycle hook 不能让 stack 等。 |
| 80 | 02_配置管理与IaC | cfn-init 与 cfn-signal 实例引导 | 单选 | D | 在一组由 AWS CloudFormation 创建和维护的 Auto Scaling 组中的 Amazon EC2 实例上运行的应用程序需要一个配置文件才能运行。一位 DevOps 工程师希望实例在启动时拥有最新的配置文件，并且希望在更新 CloudFormation 模板时，配置文件的更改能以最小的延迟反映到所有实例上。公司政策要求将应用程序配置文件与 AWS 基础设施配置文件一起保存在源代码控制中。<br>哪种解决方案能实现这一目标？<br>A. 在 CloudFormation 模板中添加一个 AWS Config 规则。将配置文件内容放入规则的 InputParameters 属性中，并将 Scope 属性设置为 EC2 自动扩展组。添加一个将 AWS Systems Manager 资源数据同步资源添加到模板中，以轮询配置更新。<br>B. 在 CloudFormation 模板中，添加一个 EC2 启动模板资源。将配置文件的内容放入启动模板中。配置 cfn-init 脚本在实例启动时运行，并配置 cfn-hup 脚本轮询配置的更新。<br>C. 在 CloudFormation 模板中，添加一个 EC2 启动模板资源。将配置文件的内容放入启动模板中。在模板中添加一个 AWS Systems Manager 资源数据同步资源，以轮询配置的更新。<br>D. 在 CloudFormation 模板中添加 CloudFormation 初始化元数据。将配置文件的内容放入元数据中。配置 cfn-init 脚本在实例启动时运行，并配置 cfn-hup 脚本轮询配置的更新。 | CloudFormation::Init metadata + cfn-init 启动执行 + cfn-hup 轮询更新 + cfn-signal 通知结果；修改 UserData 不会让运行中实例重跑，可改 cfn-init/hup 或 SSM State Manager。 |
| 196 | 02_配置管理与IaC | cfn-init 与 cfn-signal 实例引导 | 多选 | BE | 一位 DevOps 工程师创建了一个 AWS CloudFormation 模板，用于在亚马逊上部署应用程序。<br>EC2 实例。这些 EC2 实例运行的是 Amazon Linux 操作系统。应用程序通过包含用户数据的 shell 脚本部署到 EC2 实例上。EC2 实例具有一个 IAM 实例配置文件，该配置文件包含一个附加了AmazonSSMManagedinstanceCore 管理策略的 IAM 角色。<br>DevOps 工程师已在 CloudFormation 模板中修改了用户数据以安装应用程序的新版本，并已应用了堆栈更新。然而，运行中的 EC2 实例上的应用程序并未更新。工程师需要确保将应用程序的更改安装到运行中的 EC2 实例上。<br>哪两种步骤的组合能满足这些要求？（选择两项。）<br>A. 将用户数据内容配置为使用多用途互联网邮件扩展（MIME）多部分格式。在 text/cloud-config 部分将 scripts-user 参数设置为 always 。<br>B. 重构用户数据命令以使用 cfn-init 辅助脚本。更新用户数据以安装和配置 cfn-hup 和 cfn-init 辅助脚本，以监控并应用元数据更改。<br>C. 为 EC2 实例配置一个 EC2 启动模板。创建一个新的 EC2 自动缩放组。将自动缩放组与 EC2 启动模板相关联。为自动缩放组使用 AutoScalingScheduledAction 更新策略。<br>D. 重构用户数据命令以使用 AWS 系统管理器文档（SSM 文档）。在用户数据中添加一个 AWS CLI 命令，使用系统管理器运行命令将 SSM 文档应用于 EC2 实例。<br>E. 将用户数据命令重构为使用 AWS 系统管理器文档（SSM 文档）。使用系统管理器状态管理器在SSM 文档和 EC2 实例之间创建关联。 | CloudFormation::Init metadata + cfn-init 启动执行 + cfn-hup 轮询更新 + cfn-signal 通知结果；修改 UserData 不会让运行中实例重跑，可改 cfn-init/hup 或 SSM State Manager。 |
| 375 | 03_弹性云方案 | 故障隔离与混沌工程 | 单选 | C | 一家公司使用 AWS CodePipeline 中的管道来部署应用程序。该公司创建了一个 AWS 故障注入服务（AWS FIS）实验模板来测试应用程序的弹性。一位 DevOps 工程师需要将该实验集成到管道中。<br>哪种解决方案能满足这一要求？<br>A. 在管道中配置一个新的阶段，其中包含一个 AWS FIS 操作。配置该操作以引用 AWS FIS 实验模板。授予管道启动实验的权限。<br>B. 创建一个 Amazon EventBridge 调度器。授予该调度器启动 AWS FIS 实验的权限。在管道中配置一个新阶段，其中包括调用 EventBridge 调度器的操作。<br>C. 创建一个 AWS Lambda 函数来启动 AWS FIS 实验。授予该 Lambda 函数启动实验的权限。在管道中创建一个新阶段，该阶段包含一个 Lambda 操作。将操作设置为调用该 Lambda 函数。<br>D. 将 AWS FIS 实验模板导出到 Amazon S3 存储桶。创建一个具有启动 AWS FIS 实验的构建规范的 AWS CodeBuild 单元测试项目。授予 CodeBuild 项目启动实验的权限。在管道中配置一个新阶段，其中包括运行 CodeBuild 单元测试项目的操作。 | AWS FIS experiment template；集成 CodePipeline 用 Lambda action 调 StartExperiment，无原生 FIS action；避免 EventBridge Scheduler 异步/CodeBuild。 |
| 341 | 04_监控与日志 | CloudWatch 指标流 | 单选 | A | 一家公司在同一个 AWS 账户中运行多个应用程序。这些应用程序将日志发送到 Amazon CloudWatch。<br>一个数据分析团队需要从应用程序中收集性能指标和自定义指标。该团队需要在将数据存储到 Amazon S3 存储桶之前对指标数据进行转换。该团队必须自动收集添加到 CloudWatch 命名空间中的任何新指标。<br>哪种解决方案能在操作开销最小的情况下满足这些要求？<br>A. 配置一个 CloudWatch 指标流，使其包含来自应用程序和 CloudWatch 命名空间的指标。将指标流配置为将指标传递到 Amazon Data Firehose 交付流。将 Firehose 交付流配置为调用 AWS Lambda 函数来转换数据。将交付流配置为将转换后的数据发送到 S3 存储桶。<br>B. 配置一个 CloudWatch 指标流，使其包含所有指标，并将这些指标传递给 Amazon Data Firehose 交付流。配置 Firehose 交付流以调用一个 AWS Lambda 函数来转换数据。配置交付流以将转换后的数据发送到S3 存储桶。<br>C. 为 CloudWatch 日志配置指标筛选器以创建自定义指标。配置 CloudWatch 指标流将应用程序指标传递到 S3 存储桶。<br>D. 在应用程序日志组上配置订阅筛选器，以指向 Amazon Data Firehose 交付流。配置 Firehose 交付流以调用 AWS Lambda 函数来转换数据。配置交付流将转换后的数据发送到 S3 存储桶。 | CloudWatch metric stream → Firehose → Lambda transform → S3；按 namespace/metric 过滤并自动包含新指标；区分日志 subscription filter 与 metric filter。 |
| 416 | 04_监控与日志 | 健康检查与合成监控 | 单选 | D | 一家公司已在亚马逊弹性容器服务（Amazon ECS）集群上部署了一个新的基于微服务的应用程序。<br>每次部署后，该公司都希望在将流量路由到新应用版本之前，验证关键的用户流程和 API 端点。<br>公司必须实施自动化解决方案，以检测新部署中的问题，并在必要时启动回滚操作。<br>哪种解决方案能在操作开销最小的情况下满足这些要求？<br>A. 为 ECS 集群设置 Amazon CloudWatch 应用程序洞察。创建一个 Amazon EventBridge 规则以调用AWS Lambda 函数来分析任务状态。编写 Lambda 函数，使其使用 ECS UpdateService API 调用来启动回滚操作，如果特定百分比的任务失败。<br>B. 为 ECS 集群设置 Amazon CloudWatch 应用程序洞察。配置应用程序洞察以监控关键用户旅程和API 调用中微服务的关键性能指标。根据洞察创建 CloudWatch 警报。使用 Amazon EventBridge调用 AWS Step Functions 工作流来评估警报。配置工作流，必要时使用警报与 Amazon ECS 内置集成来启动回滚操作。<br>C. 创建 CloudWatch Synthetics 健康检查，模拟关键用户旅程和 API 调用。为所有微服务实施 AWS X-Ray 跟踪，并将跟踪发送到 CloudWatch。根据错误率和延迟指标创建 CloudWatch 警报。创建一个 AWS Lambda 函数来分析跟踪，并在必要时使用警报与 Amazon ECS 的内置集成来启动回滚操作。<br>D. 创建 CloudWatch Synthetics 健康检查程序，模拟关键用户旅程和 API 调用。配置这些健康检查程序针对新部署运行。创建 CloudWatch 警报，当健康检查程序失败时触发警报。利用警报与 Amazon ECS 内置的集成，在流量路由到新部署之前触发警报时启动回滚操作。 | CloudWatch Synthetics canary 模拟关键用户旅程/API，部署后先验证再切流量；canary 失败 alarm 触发 ECS 部署回滚；ALB health check 只查单端点。 |
| 355 | 04_监控与日志 | 日志加密与敏感数据保护 | 单选 | A | DevOps 管理员负责管理公司 Amazon CloudWatch Logs 日志组的安全。公司的安全政策规定，员工 ID 除授权人员外不得在日志中显示。员工 ID 的格式为 Emp-XXXXXX，其中每个 X 代表一位数字。<br>一次审计发现员工 ID 出现在一个单独的日志文件中。该日志文件可供工程师访问，但工程师无权查看员工 ID。目前，工程师拥有一个 AWS IAM 身份中心权限，允许其对账户中的所有资源执行日志操作。<br>管理员必须对员工 ID 进行屏蔽，以确保包含员工 ID 的新日志条目不会被未经授权的人员看到。<br>哪种解决方案能在运营效率方面最符合这些要求？<br>A. 在日志组上创建新的数据保护策略。添加一个 Emp-\d{6} 自定义数据标识符配置。创建一个 IAM 策略，该策略对资源上的“Action":"logs:Unmask" 权限具有拒绝操作。将该策略附加到工程账户。<br>B. 在日志组上创建新的数据保护策略。为个人数据类别添加托管数据标识符。创建一个 IAM 策略，该策略对资源具有“NotAction”为“logs:Unmask”的拒绝操作。将该策略附加到工程账户。<br>C. 创建一个 AWS Lambda 函数来解析日志文件条目，移除员工 ID，并将结果写入新的日志文件。在日志组上创建一个 Lambda 订阅筛选器，并选择该 Lambda 函数。向日志组授予 lambda: InvokeFunction 权限。<br>D. 创建一个将 Amazon S3 存储桶作为目标的 Amazon Data Firehose 传输流。在日志组上创建一个使用该 Firehose 传输流的订阅筛选器。移除工程账户上的“logs:*”权限。在具有 Emp-\d{6} 自定义标识符的 S3 存储桶上创建一个 Amazon Macie 任务。 | CloudWatch Logs data protection policy + 自定义 data identifier 正则 Emp-\d{6} mask 新日志；IAM Deny logs:Unmask；不追溯已有日志；KMS 加密不等于脱敏。 |
| 243 | 04_监控与日志 | 跨账户可观测性与仪表盘 | 多选 | ACE | 一家公司的应用程序有一个 API，用于获取工作负载指标。该公司需要对这些指标进行审计、分析和可视化，以便大规模地检测问题。<br>哪些步骤组合能满足这些要求？（选择三项。）<br>A. 配置一个 Amazon EventBridge 计划，以调用一个 AWS Lambda 函数，该函数会调用 API 来获取工作负载指标。将工作负载指标数据存储在 Amazon S3 存储桶中。<br>B. 配置一个 Amazon EventBridge 计划，以调用一个 AWS Lambda 函数，该函数会调用 API 来获取工作负载指标。将工作负载指标数据存储在启用了 DynamoDB 流的 Amazon DynamoDB 表中。<br>C. 创建一个 AWS Glue 爬虫来对 Amazon S3 存储桶中的工作负载指标数据进行编目。在 Amazon Athena中为编目的数据创建视图。<br>D. 将 AWS Glue 爬虫连接到 Amazon DynamoDB 流，以对工作负载指标数据进行编目。在 Amazon Athena中为编目的数据创建视图。<br>E. 从 Amazon Athena 视图创建 Amazon QuickSight 数据集。创建一个 QuickSight 分析，将工作负载指标数据可视化为仪表板。<br>F. 创建一个包含自定义小部件的 Amazon CloudWatch 控制面板，这些小部件可调用 AWS Lambda 函数。配置 Lambda 函数以从 Amazon Athena 视图中查询工作负载指标数据。 | EventBridge schedule→Lambda 拉 API→S3→Glue crawler→Athena views→QuickSight dashboard；不要 DynamoDB stream 或 CloudWatch custom widget 调 Lambda 查 Athena。 |
| 73 | 05_事件响应 | Auto Scaling 活动与生命周期排查 | 单选 | A | 一家公司有一个运行在亚马逊 EC2 实例上的应用程序，这些实例位于一个自动扩展组中。当应用程序启动时，它需要先处理来自亚马逊 S3 存储桶的数据，然后才能开始响应请求。<br>存储在 S3 存储桶中的数据量正在增加。当自动扩展组添加新实例时，应用程序现在需要花费数分钟来下载和处理数据，才能开始响应请求。该公司必须缩短新 EC2 实例准备好响应请求所需的时间。<br>哪种解决方案是降低应用程序启动时间的最具成本效益的方法？<br>A. 为自动扩展组配置一个包含处于停止状态的预热 EC2 实例的预热池。在自动扩展组上配置一个自动扩展：EC2 实例启动生命周期挂钩。修改应用程序，使其在准备好处理请求时完成生命周期挂钩。<br>B. 增加自动扩展组的最大实例数。在自动扩展组上配置一个生命周期挂钩 autoscaling:EC2_ INSTANCE_LAUNCHING。修改应用程序，使其在准备好处理请求时完成生命周期挂钩。<br>C. 为自动扩展组配置一个包含处于运行状态的预热 EC2 实例的暖池。在自动扩展组上配置一个autoscaling:EC2_INSTANCE_LAUNCHING 生命周期挂钩。修改应用程序，使其在准备好处理请求时完成生命周期挂钩。<br>D. 增加自动扩展组的最大实例数。在自动扩展组上配置一个生命周期挂钩 autoscaling:EC2_INSTANCE_ LAUNCHING。修改应用程序以完成生命周期挂钩，并在应用程序准备好处理请求时将新实例置于备用状态。 | Q73 warm pool（Stopped 便宜）+ EC2_INSTANCE_LAUNCHING lifecycle hook 等应用处理完 S3 数据；Q165 AMI 被删→从运行实例建新 AMI→新 launch template→更新 ASG。 |
| 165 | 05_事件响应 | Auto Scaling 活动与生命周期排查 | 多选 | ABE | 一家公司构建了一个应用程序，该程序在 Amazon EC2 实例前使用应用负载均衡器，这些实例位于一个自动扩展组中。该应用程序是无状态的。自动扩展组使用自定义 AMI。<br>这是完全预构建好的。EC2 实例没有自定义的引导过程。<br>自动扩展组使用的 AMI 最近已被删除。由于 AMI ID 不存在，自动扩展组的扩展活动显示失败。<br>DevOps 工程师应采取哪些步骤组合来满足这些要求？（选择三项。）<br>A. 创建一个使用新 AMI 的新启动模板。<br>B. 更新自动扩展组以使用新的启动模板。<br>C. 将自动扩展组的期望容量减少至 0。<br>D. 将自动扩展组的期望容量增加 1。<br>E. 从自动扩展组中的运行中的 EC2 实例创建一个新的 AMI。<br>F. 通过复制 EC2 实例所使用的操作系统的最新公共 AMI 来创建一个新的 AMI。 | Q73 warm pool（Stopped 便宜）+ EC2_INSTANCE_LAUNCHING lifecycle hook 等应用处理完 S3 数据；Q165 AMI 被删→从运行实例建新 AMI→新 launch template→更新 ASG。 |
| 265 | 05_事件响应 | Lambda 与 Step Functions 修复编排 | 单选 | D | 一家公司正在运行一个定制开发的应用程序来处理记录。所有组件都在一个自动扩展组中的亚马逊 EC2 实例上运行。每条记录的处理是一个多步骤的顺序操作，计算密集型。每个步骤总是能在5 分钟或更短时间内完成。<br>当前系统的一个局限性在于，如果任何步骤失败，应用程序就必须从头开始重新处理该记录。公司希望更新架构，使应用程序只需重新处理失败的步骤。<br>满足这些要求的最高效的操作解决方案是什么？<br>A. 创建一个网络应用程序，将记录写入亚马逊 S3。使用 S3 事件通知发布到亚马逊简单通知服务（Amazon SNS）主题。使用 EC2 实例轮询亚马逊 SNS然后开始处理。将中间结果保存到亚马逊 S3，以便传递给下一步。<br>B. 在应用程序中使用逻辑执行处理步骤。将应用程序代码转换为在容器中运行。使用 AWS Fargate 来管理容器实例。配置容器使其能够调用自身，以便将状态从一个步骤传递到下一个步骤。<br>C. 创建一个网络应用程序，将记录传递到 Amazon Kinesis 数据流。通过使用 Kinesis 数据流和 AWS Lambda 函数来解耦处理过程。<br>D. 创建一个网络应用程序，将记录传递给 AWS Step Functions。将处理过程分解为 Step Functions 任务和AWS Lambda 函数。 | 多步骤只重试失败步骤用 Step Functions state 级 retry/catch；S3 ObjectCreated→EventBridge 直接启动状态机；Parallel；Standard vs Express 按场景选。 |
| 337 | 05_事件响应 | Lambda 与 Step Functions 修复编排 | 多选 | AD | 一家公司运行着一个应用程序，该程序将工件存储在 Amazon S3 存储桶中。该应用程序拥有庞大的用户群。该应用程序向 S3 存储桶写入大量对象。该公司已为该 S3 存储桶启用了事件通知功能。<br>当应用程序将对象写入 S3 存储桶时，需要同时执行多个处理任务。公司的 DevOps 团队需要创建一个 AWS Step Functions 工作流来协调这些处理任务。<br>DevOps 团队应采取哪两种步骤组合才能以最低的运营开销满足这些要求？（选择两项。）<br>A. 创建一个标准工作流，其中包含一个并行状态，用于定义处理任务。创建一个异步快速工作流，其中包含一个并行状态，用于定义处理任务。<br>B. 创建一个包含定义处理任务的映射状态的同步 Express 工作流。<br>C. 创建一个 Amazon EventBridge 规则，用于匹配新 S3 对象创建的事件。配置 EventBridge 规则以调用 AWS Lambda 函数。配置 Lambda 函数以启动处理工作流。<br>D. 创建一个 Amazon EventBridge 规则，用于匹配新 S3 对象创建的事件。配置 EventBridge规则以启动处理工作流。 | 多步骤只重试失败步骤用 Step Functions state 级 retry/catch；S3 ObjectCreated→EventBridge 直接启动状态机；Parallel；Standard vs Express 按场景选。 |
| 182 | 05_事件响应 | Trusted Advisor 与服务配额监控 | 单选 | B | 一家公司有多个开发团队在一个共享的 AWS 账户中工作。这些团队的高级经理希望在账户的服务资源接近上限时，通过第三方 API 调用收到提醒。<br>哪种解决方案能以最少的开发工作量实现这一目标？<br>A. 创建一个定期运行的 Amazon EventBridge 规则，并将其目标设置为一个 AWS Lambda 函数。在 Lambda函数中，评估 AWS 环境的当前状态，并将已部署资源的值与账户的服务限制进行比较。如果账户即将达到服务限制，则通知高级经理。<br>B. 部署一个 AWS Lambda 函数来刷新 AWS 可信顾问检查，并配置一个 Amazon EventBridge 规则以定期运行该 Lambda 函数。创建另一个 EventBridge 规则，其事件模式匹配可信顾问事件，并将目标设置为一个Lambda 函数。在目标 Lambda 函数中，通知高级经理。<br>C. 部署一个 AWS Lambda 函数来刷新 AWS 健康仪表板检查，并配置一个创建一个 Amazon EventBridge 规则，定期运行 Lambda 函数。再创建一个 EventBridge 规则，其事件模式匹配健康仪表板事件，并将目标设置为另一个 Lambda 函数。在该目标 Lambda 函数中，通知高级经理。<br>D. 添加一个定期运行的 AWS Config 自定义规则，检查 AWS 服务限制状态，并将通知流式传输到 Amazon Simple Notification Service （Amazon SNS） 主题。部署一个 AWS Lambda 函数以通知高级经理，并将该 Lambda 函数订阅到 SNS 主题。 | 定时 Lambda 调 RefreshTrustedAdvisorCheck；EventBridge 匹配 Trusted Advisor 事件→Lambda 通知第三方 API；不是 Health Dashboard/Config custom rule。 |
| 433 | 06_安全与合规 | Secrets Manager 凭证轮换 | 单选 | D | 公司要求所有员工通过 AWS Systems Manager 参数存储来访问密钥和参数。所有密钥必须每 60 天自动轮换一次。<br>DevOps 工程师必须添加一个新的密钥，以便应用程序能够访问 Amazon ElastiCache（Redis OSS）集群。<br>哪种解决方案能在最少的操作开销下满足这些要求？<br>A. 在 AWS Secrets Manager 中创建密钥，启用托管轮换，并将轮换频率设置为 60 天。配置应用程序通过参数存储中的完整限定路径来引用该密钥值。<br>B. 在参数存储中创建密钥，启用自动轮换，并将轮换频率设置为60天。配置应用程序通过参数存储中的完整路径引用该密钥值。<br>C. 在参数存储中创建密钥。创建一个 AWS Lambda 函数以轮换该密钥。配置 Amazon EventBridge 事件，每60 天调用一次该 Lambda 函数。配置应用程序向参数存储提供唯一的密钥名称以获取该密钥。<br>D. 在 AWS Secrets Manager 中创建密钥。启用通过 AWS Lambda 函数进行轮换。使用 Secrets Manager 提供的用于 ElastiCache（Redis OSS）密钥的 Lambda 模板。将轮换计划设置为 60 天。在 Secrets Manager 中设置轮换窗口时长。配置应用程序在访问密钥时，向参数存储提供完整的保留路径。 | Parameter Store 无自动轮换；密钥放 Secrets Manager 自动轮换（ElastiCache Redis Lambda rotation template，60 天）；应用用 Parameter Store 保留路径 /aws/reference/secretsmanager/ 读取。 |
| 15 | 06_安全与合规 | 安全组与网络 ACL 设计 | 单选 | C | 要运行应用程序，DevOps 工程师会在公共子网中启动具有公共 IP 地址的 Amazon EC2 实例。用户数据脚本在实例启动时获取应用程序构件并将其安装在实例上。现在，由于应用程序的安全分类发生变化，要求这些实例在运行时不能访问互联网。虽然实例成功启动并显示为正常运行，但应用程序似乎并未安装。<br>以下哪一项在符合新规则的情况下应能成功安装该应用程序？<br>A. 在带有弹性 IP 地址的公共子网中启动实例。应用程序安装并运行后，运行一个脚本将弹性 IP 地址解除关联。<br>B. 设置一个 NAT 网关。将 EC2 实例部署到私有子网。更新私有子网的路由表，将 NAT 网关设置为默认路由。<br>C. 将应用程序构件发布到 Amazon S3 存储桶，并为 S3 创建一个 VPC 端点。为 EC2 实例分配一个 IAM 实例配置文件，以便它们可以从 S3 存储桶读取应用程序构件。<br>D. 为应用程序实例创建一个安全组，并仅允许向工件存储库发送出站流量。安装完成后删除该安全组规则。 | SG 有状态/NACL 无状态；Q15 无公网安装应用：S3 gateway VPC endpoint + instance profile（NAT/EIP 不合规）；Q86 同 CIDR 多账户微服务：NLB + PrivateLink endpoint service/endpoint + endpoint DNS。 |
| 86 | 06_安全与合规 | 安全组与网络 ACL 设计 | 单选 | B | 一家公司有 20 个服务团队。每个服务团队负责自己的微服务。每个服务团队为其微服务使用单独的AWS 账户，并使用具有 192.168.0.0/22 CIDR 块的 VPC。该公司使用 AWS Organizations 来管理这些AWS 账户。<br>每个服务团队都在多个亚马逊 EC2 实例上托管其微服务，这些实例位于应用负载均衡器之后。微服务之间通过公共互联网进行通信。公司的安全团队发布了一项新指南，规定所有微服务之间的通信必须通过专用网络连接使用 HTTPS，且不能通过公共互联网传输。<br>一位 DevOps 工程师必须实施一种解决方案，以履行这些职责，并将每个服务团队所需进行的变更数量降至最低。<br>哪种解决方案能满足这些要求？<br>A. 在 AWS 组织中创建一个新的 AWS 账户。在该账户中创建一个 VPC，并使用 AWS 资源访问管理器将此 VPC 的私有子网与组织共享。指示服务团队在共享的私有子网中启动新的网络负载均衡器（NLB）和 EC2 实例。使用 NLB 的 DNS 名称在微服务之间进行通信。<br>B. 在每个微服务的虚拟私有云（VPC）中创建一个网络负载均衡器（NLB）。使用 AWS PrivateLink 在每个 AWS 账户中为 NLB 创建 VPC 端点。在其他每个 AWS 账户中为每个 VPC 端点创建订阅。使用 VPC 端点的 DNS 名称在微服务之间进行通信。<br>C. 在每个微服务的虚拟私有云（VPC）中创建一个网络负载均衡器（NLB）。创建 VPC 对等连接在每个微服务的虚拟私有云（VPC）之间建立连接。更新每个 VPC 的路由表以使用对等链接。使用网络负载均衡器（NLB）的 DNS 名称在微服务之间进行通信。<br>D. 在 AWS 组织中创建一个新的 AWS 账户。在该账户中创建一个传输网关，并使用 AWS 资源访问管理器将传输网关与组织共享。在每个微服务 VPC 中，创建一个到共享传输网关的传输网关连接。更新每个VPC 的路由表以使用传输网关。在每个微服务 VPC 中创建一个网络负载均衡器（NLB）。使用 NLB的 DNS 名称在微服务之间进行通信。 | SG 有状态/NACL 无状态；Q15 无公网安装应用：S3 gateway VPC endpoint + instance profile（NAT/EIP 不合规）；Q86 同 CIDR 多账户微服务：NLB + PrivateLink endpoint service/endpoint + endpoint DNS。 |
| 60 | 06_安全与合规 | 审计与取证 | 单选 | B | 一家视频分享公司将其视频存储在亚马逊 S3 上。该公司注意到视频访问请求突然增多，但并不清楚哪些视频最受欢迎。该公司需要确定视频文件的一般访问模式。这种模式包括在给定的一天内访问特定文件的用户数量以及对某些文件的拉取请求数量。<br>公司怎样才能以最少的努力满足这些要求？<br>A. 启用 S3 服务器访问日志记录。将访问日志导入到 Amazon Aurora 数据库中。使用 Aurora SQL 查询来分析访问模式。<br>B. 启用 S3 服务器访问日志记录。使用 Amazon Athena 创建一个包含日志文件的外部表。使用 Athena 创建一个 SQL 查询来分析访问模式。<br>C. 对于每个 S3 对象访问事件，调用一个 AWS Lambda 函数。配置该 Lambda 函数，将文件访问信息（例如用户、S3 存储桶和文件键）写入 Amazon Aurora 数据库。使用 Aurora SQL 查询来分析访问模式。<br>D. 对每个 S3 对象访问事件记录一条 Amazon CloudWatch Logs 日志消息。配置一个 CloudWatch Logs 日志流，将文件访问信息（例如用户、S3 存储桶和文件键）写入 Amazon Kinesis Data Analytics for SQL 应用程序。执行滑动窗口分析。 | Q60 S3 server access logging→Athena 外部表分析访问模式；Q320 CloudTrail organization trail→S3→Athena partition projection 查全组织 top users/roles。 |
| 320 | 06_安全与合规 | 审计与取证 | 单选 | C | 一家公司在 AWS 组织中拥有多个 AWS 账户，该组织启用了所有功能。该公司的 DevOps 管理员需要提高公司所有 AWS 账户的安全性。管理员需要确定所有账户中使用频率最高的用户和角色。<br>哪种解决方案能在运营效率方面最符合这些要求？<br>A. 在 AWS CloudTrail 中创建一个新的组织跟踪。配置该跟踪以将日志事件发送到 Amazon CloudWatch Logs。为 userIdentity.arn 日志字段创建 CloudWatch 贡献者洞察规则。在 CloudWatch 贡献者洞察中查看结果。<br>B. 使用 AWS 身份和访问管理访问分析器为组织创建未使用的访问分析。查看分析器结果，并确定每个发现是否具有工作负载所需的预期权限级别。<br>C. 在 AWS CloudTrail 中创建一个新的组织跟踪。在 Amazon Athena 中创建一个使用分区投影的表。使用 CloudTrail 数据加载 Athena 表。查询 Athena 表以找出使用最多的用户和角色。<br>D. 使用 Organizations 为每个账户生成服务访问报告。从结果中提取“最后访问日期”和“最后访问账户”字段，以找出主要的用户和角色。 | Q60 S3 server access logging→Athena 外部表分析访问模式；Q320 CloudTrail organization trail→S3→Athena partition projection 查全组织 top users/roles。 |

## 14_2027-01-01完成总览

| 【最新 2027-01-01】DOP-C02 全部 477 题完成复盘（2027-01-01） |  |  |  |  |
|---|---|---|---|---|
| 指标 | 数值 |  |  |  |
| 总题数 | 477 |  |  |  |
| 已作答 | 477 |  |  |  |
| 未作答 | 0 |  |  |  |
| 答对 | 241 |  |  |  |
| 答错 | 236 |  |  |  |
| 正确率 | 50.5% |  |  |  |
| 标记 | 84 |  |  |  |
| 2026-12-29 后新完成 | 205 |  |  |  |
| 新完成答对 | 101 |  |  |  |
| 新完成答错 | 104 |  |  |  |
| 旧错题仍错 | 132 |  |  |  |
| 新增错题 | 104 |  |  |  |
| 知识点覆盖 | 91/91 |  |  |  |
| 领域 | 总题数 | 答对 | 答错 | 正确率 |
| 01_SDLC自动化 | 118 | 62 | 56 | 52.5% |
| 02_配置管理与IaC | 57 | 26 | 31 | 45.6% |
| 03_弹性云方案 | 81 | 45 | 36 | 55.6% |
| 04_监控与日志 | 55 | 31 | 24 | 56.4% |
| 05_事件响应 | 67 | 30 | 37 | 44.8% |
| 06_安全与合规 | 99 | 47 | 52 | 47.5% |
| 新增 104 道错题 |  |  |  |  |
| Q1 |  |  |  |  |
| Q6 |  |  |  |  |
| Q7 |  |  |  |  |
| Q9 |  |  |  |  |
| Q11 |  |  |  |  |
| Q24 |  |  |  |  |
| Q28 |  |  |  |  |
| Q40 |  |  |  |  |
| Q41 |  |  |  |  |
| Q44 |  |  |  |  |
| Q45 |  |  |  |  |
| Q48 |  |  |  |  |
| Q50 |  |  |  |  |
| Q51 |  |  |  |  |
| Q53 |  |  |  |  |
| Q54 |  |  |  |  |
| Q70 |  |  |  |  |
| Q71 |  |  |  |  |
| Q88 |  |  |  |  |
| Q92 |  |  |  |  |
| Q95 |  |  |  |  |
| Q102 |  |  |  |  |
| Q105 |  |  |  |  |
| Q109 |  |  |  |  |
| Q110 |  |  |  |  |
| Q113 |  |  |  |  |
| Q127 |  |  |  |  |
| Q129 |  |  |  |  |
| Q136 |  |  |  |  |
| Q138 |  |  |  |  |
| Q140 |  |  |  |  |
| Q153 |  |  |  |  |
| Q165 |  |  |  |  |
| Q171 |  |  |  |  |
| Q173 |  |  |  |  |
| Q179 |  |  |  |  |
| Q180 |  |  |  |  |
| Q181 |  |  |  |  |
| Q196 |  |  |  |  |
| Q197 |  |  |  |  |
| Q201 |  |  |  |  |
| Q206 |  |  |  |  |
| Q208 |  |  |  |  |
| Q216 |  |  |  |  |
| Q222 |  |  |  |  |
| Q223 |  |  |  |  |
| Q224 |  |  |  |  |
| Q226 |  |  |  |  |
| Q229 |  |  |  |  |
| Q241 |  |  |  |  |
| Q245 |  |  |  |  |
| Q249 |  |  |  |  |
| Q251 |  |  |  |  |
| Q259 |  |  |  |  |
| Q264 |  |  |  |  |
| Q267 |  |  |  |  |
| Q268 |  |  |  |  |
| Q269 |  |  |  |  |
| Q278 |  |  |  |  |
| Q286 |  |  |  |  |
| Q296 |  |  |  |  |
| Q297 |  |  |  |  |
| Q299 |  |  |  |  |
| Q301 |  |  |  |  |
| Q303 |  |  |  |  |
| Q310 |  |  |  |  |
| Q313 |  |  |  |  |
| Q318 |  |  |  |  |
| Q334 |  |  |  |  |
| Q336 |  |  |  |  |
| Q337 |  |  |  |  |
| Q344 |  |  |  |  |
| Q351 |  |  |  |  |
| Q354 |  |  |  |  |
| Q361 |  |  |  |  |
| Q362 |  |  |  |  |
| Q365 |  |  |  |  |
| Q366 |  |  |  |  |
| Q368 |  |  |  |  |
| Q369 |  |  |  |  |
| Q370 |  |  |  |  |
| Q371 |  |  |  |  |
| Q378 |  |  |  |  |
| Q381 |  |  |  |  |
| Q389 |  |  |  |  |
| Q394 |  |  |  |  |
| Q398 |  |  |  |  |
| Q402 |  |  |  |  |
| Q403 |  |  |  |  |
| Q409 |  |  |  |  |
| Q417 |  |  |  |  |
| Q418 |  |  |  |  |
| Q426 |  |  |  |  |
| Q428 |  |  |  |  |
| Q431 |  |  |  |  |
| Q445 |  |  |  |  |
| Q455 |  |  |  |  |
| Q458 |  |  |  |  |
| Q459 |  |  |  |  |
| Q461 |  |  |  |  |
| Q462 |  |  |  |  |
| Q466 |  |  |  |  |
| Q473 |  |  |  |  |
| Q477 |  |  |  |  |

## 15_全部477题状态与错题核查

| 练习位置 | 原题号 | 领域 | 考点 | 你的答案 | 正确答案 | 结果 | 是否标记 | 是否新完成 | 是否新增错题 | 错题批次 | 违背基本事实点 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 83 | 01_SDLC自动化 | CodeDeploy 部署与生命周期钩子 | BC | AD | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 2 | 276 | 01_SDLC自动化 | CodePipeline 流水线编排 | BDE | ADE | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 3 | 383 | 03_弹性云方案 | Route 53 路由策略与区域切换 | A | A | 正确 |  |  |  |  |  |
| 4 | 272 | 03_弹性云方案 | S3 跨区域复制与多区域接入点 | BDF | ABC | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 5 | 144 | 01_SDLC自动化 | CodeBuild 构建与测试自动化 | B | B | 正确 |  |  |  |  |  |
| 6 | 217 | 05_事件响应 | Kinesis 事件流处理 | BDF | ABF | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 7 | 233 | 06_安全与合规 | IAM 最小权限与角色设计 | AB | AE | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 8 | 325 | 04_监控与日志 | CloudWatch Logs 与 Logs Insights | CD | CD | 正确 |  |  |  |  |  |
| 9 | 33 | 06_安全与合规 | 补丁基线与 Patch Manager | A | A | 正确 | 是 |  |  |  |  |
| 10 | 98 | 03_弹性云方案 | EC2 Auto Scaling | B | B | 正确 |  |  |  |  |  |
| 11 | 237 | 05_事件响应 | EventBridge 事件驱动响应 | CEF | BCE | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 12 | 248 | 03_弹性云方案 | Aurora 与 DynamoDB 数据层弹性 | A | A | 正确 |  |  |  |  |  |
| 13 | 293 | 01_SDLC自动化 | 蓝绿金丝雀滚动与全量部署 | D | A | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 14 | 372 | 01_SDLC自动化 | 跨账户流水线与审批门禁 | A | A | 正确 |  |  |  |  |  |
| 15 | 411 | 01_SDLC自动化 | CodePipeline 流水线编排 | A | A | 正确 |  |  |  |  |  |
| 16 | 399 | 05_事件响应 | AWS Health 事件集成 | B | B | 正确 |  |  |  |  |  |
| 17 | 436 | 05_事件响应 | 变更失败回滚 | A | A | 正确 |  |  |  |  |  |
| 18 | 158 | 05_事件响应 | AWS Health 事件集成 | D | D | 正确 | 是 |  |  |  |  |
| 19 | 238 | 06_安全与合规 | 漏洞扫描与 Inspector | DE | AE | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 20 | 68 | 01_SDLC自动化 | SAM 与 Lambda 别名渐进部署 | B | B | 正确 |  |  |  |  |  |
| 21 | 306 | 04_监控与日志 | 容器可观测性与托管 Prometheus | ACF | ACF | 正确 | 是 |  |  |  |  |
| 22 | 122 | 06_安全与合规 | 跨账户访问与信任策略 | ADF | ADE | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 23 | 329 | 06_安全与合规 | IAM 最小权限与角色设计 | D | D | 正确 |  |  |  |  |  |
| 24 | 308 | 05_事件响应 | Config 规则自动修复 | C | A | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 25 | 382 | 02_配置管理与IaC | CloudFormation StackSets | A | B | 错误 | 是 |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 26 | 353 | 05_事件响应 | Config 规则自动修复 | A | A | 正确 | 是 |  |  |  |  |
| 27 | 35 | 03_弹性云方案 | S3 跨区域复制与多区域接入点 | D | A | 错误 | 是 |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 28 | 453 | 02_配置管理与IaC | Systems Manager Automation 与 State Manager | A | A | 正确 |  |  |  |  |  |
| 29 | 333 | 06_安全与合规 | 补丁基线与 Patch Manager | D | A | 错误 | 是 |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 30 | 37 | 06_安全与合规 | 跨账户访问与信任策略 | BCE | BCE | 正确 |  |  |  |  |  |
| 31 | 452 | 01_SDLC自动化 | ECS 部署控制器与断路器 | B | A | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 32 | 349 | 04_监控与日志 | CloudWatch 异常检测 | D | A | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 33 | 443 | 01_SDLC自动化 | CodeDeploy 部署与生命周期钩子 | BDE | BDE | 正确 |  |  |  |  |  |
| 34 | 271 | 03_弹性云方案 | AWS Backup 跨区域跨账户备份 | BE | AD | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 35 | 13 | 05_事件响应 | Config 规则自动修复 | B | B | 正确 |  |  |  |  |  |
| 36 | 121 | 01_SDLC自动化 | 跨账户流水线与审批门禁 | AE | BE | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 37 | 120 | 01_SDLC自动化 | 蓝绿金丝雀滚动与全量部署 | A | A | 正确 |  |  |  |  |  |
| 38 | 101 | 06_安全与合规 | Security Hub 多账户集中与自动化 | ACE | ACE | 正确 | 是 |  |  |  |  |
| 39 | 357 | 05_事件响应 | 根因分析与故障定位 | D | A | 错误 | 是 |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 40 | 4 | 05_事件响应 | Config 规则自动修复 | A | B | 错误 | 是 |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 41 | 94 | 01_SDLC自动化 | CodePipeline 流水线编排 | B | C | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 42 | 331 | 06_安全与合规 | IAM 最小权限与角色设计 | B | A | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 43 | 99 | 06_安全与合规 | 策略即代码与持续合规 | D | D | 正确 | 是 |  |  |  |  |
| 44 | 174 | 06_安全与合规 | IAM 最小权限与角色设计 | A | C | 错误 | 是 |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 45 | 108 | 02_配置管理与IaC | Parameter Store 与 Secrets Manager | B | B | 正确 |  |  |  |  |  |
| 46 | 424 | 01_SDLC自动化 | 蓝绿金丝雀滚动与全量部署 | B | B | 正确 | 是 |  |  |  |  |
| 47 | 345 | 06_安全与合规 | IAM 最小权限与角色设计 | D | D | 正确 |  |  |  |  |  |
| 48 | 131 | 01_SDLC自动化 | Amazon ECR 容器镜像仓库 | D | A | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 49 | 202 | 03_弹性云方案 | 多可用区与多区域架构 | B | B | 正确 | 是 |  |  |  |  |
| 50 | 132 | 06_安全与合规 | IAM Identity Center 与身份联合 | A | A | 正确 | 是 |  |  |  |  |
| 51 | 279 | 02_配置管理与IaC | Systems Manager Automation 与 State Manager | B | B | 正确 | 是 |  |  |  |  |
| 52 | 190 | 06_安全与合规 | IAM 最小权限与角色设计 | CD | ADE | 错误 | 是 |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 53 | 323 | 06_安全与合规 | 漏洞扫描与 Inspector | AB | AB | 正确 |  |  |  |  |  |
| 54 | 211 | 03_弹性云方案 | Application Auto Scaling 与 Lambda 并发 | BDF | ACE | 错误 | 是 |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 55 | 282 | 03_弹性云方案 | ECS 与 EKS 容器弹性 | AB | AD | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 56 | 205 | 06_安全与合规 | S3 数据保护与公开访问控制 | A | D | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 57 | 474 | 03_弹性云方案 | Route 53 路由策略与区域切换 | A | A | 正确 | 是 |  |  |  |  |
| 58 | 146 | 04_监控与日志 | CloudWatch 异常检测 | A | B | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 59 | 254 | 05_事件响应 | EventBridge 事件驱动响应 | D | D | 正确 |  |  |  |  |  |
| 60 | 212 | 05_事件响应 | EventBridge 事件驱动响应 | C | C | 正确 | 是 |  |  |  |  |
| 61 | 480 | 05_事件响应 | 安全事件响应 | D | C | 错误 | 是 |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 62 | 330 | 04_监控与日志 | CloudWatch Logs 与 Logs Insights | A | A | 正确 |  |  |  |  |  |
| 63 | 338 | 01_SDLC自动化 | ECS 部署控制器与断路器 | AD | AD | 正确 |  |  |  |  |  |
| 64 | 133 | 06_安全与合规 | 策略即代码与持续合规 | A | C | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 65 | 166 | 01_SDLC自动化 | CodeDeploy 部署与生命周期钩子 | BC | BC | 正确 |  |  |  |  |  |
| 66 | 284 | 03_弹性云方案 | SQS 与 SNS 队列背压 | B | B | 正确 |  |  |  |  |  |
| 67 | 184 | 06_安全与合规 | IAM 最小权限与角色设计 | BC | AB | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 68 | 289 | 04_监控与日志 | CloudTrail 与组织跟踪 | C | B | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 69 | 84 | 02_配置管理与IaC | Golden AMI 与 EC2 Image Builder | C | C | 正确 |  |  |  |  |  |
| 70 | 27 | 01_SDLC自动化 | Elastic Beanstalk 部署策略 | D | D | 正确 |  |  |  |  |  |
| 71 | 29 | 06_安全与合规 | 跨账户访问与信任策略 | BEF | BDE | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 72 | 66 | 06_安全与合规 | IAM 最小权限与角色设计 | B | D | 错误 | 是 |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 73 | 434 | 01_SDLC自动化 | CodeBuild 构建与测试自动化 | D | C | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 74 | 123 | 05_事件响应 | AWS Health 事件集成 | D | B | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 75 | 442 | 03_弹性云方案 | Aurora 与 DynamoDB 数据层弹性 | B | B | 正确 |  |  |  |  |  |
| 76 | 356 | 06_安全与合规 | IAM 最小权限与角色设计 | A | D | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 77 | 219 | 03_弹性云方案 | S3 跨区域复制与多区域接入点 | ACD | ADF | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 78 | 8 | 06_安全与合规 | WAF、Shield 与 Network Firewall | DE | AC | 错误 | 是 |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 79 | 163 | 02_配置管理与IaC | Organizations 与 Control Tower 账户工厂 | ACE | BCF | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 80 | 285 | 03_弹性云方案 | Route 53 路由策略与区域切换 | C | C | 正确 |  |  |  |  |  |
| 81 | 465 | 03_弹性云方案 | 无服务器弹性与异步调用 | CEF | CDF | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 82 | 319 | 06_安全与合规 | IAM 最小权限与角色设计 | D | B | 错误 | 是 |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 83 | 298 | 04_监控与日志 | 容器可观测性与托管 Prometheus | ADF | BCE | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 84 | 457 | 01_SDLC自动化 | 流水线自动化测试分层 | A | A | 正确 |  |  |  |  |  |
| 85 | 317 | 05_事件响应 | ECS 与 EKS 故障排查 | B | B | 正确 | 是 |  |  |  |  |
| 86 | 220 | 05_事件响应 | 安全事件响应 | AE | AE | 正确 | 是 |  |  |  |  |
| 87 | 19 | 02_配置管理与IaC | Organizations 与 Control Tower 账户工厂 | A | D | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 88 | 26 | 06_安全与合规 | IAM 最小权限与角色设计 | D | A | 错误 | 是 |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 89 | 358 | 06_安全与合规 | IAM 最小权限与角色设计 | AB | AB | 正确 | 是 |  |  |  |  |
| 90 | 207 | 02_配置管理与IaC | 配置漂移检测与治理 | D | D | 正确 | 是 |  |  |  |  |
| 91 | 10 | 01_SDLC自动化 | CodeBuild 构建与测试自动化 | A | C | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 92 | 78 | 03_弹性云方案 | Route 53 路由策略与区域切换 | D | D | 正确 |  |  |  |  |  |
| 93 | 340 | 06_安全与合规 | WAF、Shield 与 Network Firewall | D | D | 正确 | 是 |  |  |  |  |
| 94 | 322 | 01_SDLC自动化 | Amazon ECR 容器镜像仓库 | ACE | CEF | 错误 | 是 |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 95 | 470 | 02_配置管理与IaC | Systems Manager Automation 与 State Manager | B | C | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 96 | 376 | 01_SDLC自动化 | Amazon ECR 容器镜像仓库 | A | D | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 97 | 194 | 06_安全与合规 | IAM 最小权限与角色设计 | B | B | 正确 | 是 |  |  |  |  |
| 98 | 17 | 05_事件响应 | EventBridge 事件驱动响应 | C | C | 正确 |  |  |  |  |  |
| 99 | 74 | 06_安全与合规 | S3 数据保护与公开访问控制 | C | D | 错误 | 是 |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 100 | 236 | 02_配置管理与IaC | Systems Manager Automation 与 State Manager | B | B | 正确 | 是 |  |  |  |  |
| 101 | 342 | 06_安全与合规 | 流水线供应链安全 | D | D | 正确 |  |  |  |  |  |
| 102 | 63 | 02_配置管理与IaC | CloudFormation StackSets | C | B | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 103 | 266 | 03_弹性云方案 | AWS Backup 跨区域跨账户备份 | C | D | 错误 | 是 |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 104 | 186 | 06_安全与合规 | IAM Access Analyzer 访问分析 | D | A | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 105 | 221 | 06_安全与合规 | IAM 最小权限与角色设计 | D | C | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 106 | 396 | 05_事件响应 | ECS 与 EKS 故障排查 | D | A | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 107 | 246 | 01_SDLC自动化 | ECS 部署控制器与断路器 | B | B | 正确 | 是 |  |  |  |  |
| 108 | 262 | 01_SDLC自动化 | CodeArtifact 制品仓库 | CDE | BCD | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 109 | 429 | 01_SDLC自动化 | CodePipeline 流水线编排 | D | D | 正确 |  |  |  |  |  |
| 110 | 195 | 04_监控与日志 | CloudWatch 指标与维度 | ADE | ADF | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 111 | 309 | 05_事件响应 | Run Command 与 Session Manager | B | B | 正确 |  |  |  |  |  |
| 112 | 447 | 02_配置管理与IaC | CloudFormation Hooks 与主动控制 | C | D | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 113 | 348 | 02_配置管理与IaC | Organizations 与 Control Tower 账户工厂 | C | C | 正确 |  |  |  |  |  |
| 114 | 20 | 05_事件响应 | AWS Health 事件集成 | A | A | 正确 |  |  |  |  |  |
| 115 | 475 | 04_监控与日志 | CloudWatch Logs 与 Logs Insights | A | A | 正确 |  |  |  |  |  |
| 116 | 96 | 04_监控与日志 | CloudWatch Logs 与 Logs Insights | B | B | 正确 |  |  |  |  |  |
| 117 | 255 | 03_弹性云方案 | 数据库故障转移与切换演练 | BE | BD | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 118 | 451 | 01_SDLC自动化 | CodeBuild 构建与测试自动化 | AD | AD | 正确 |  |  |  |  |  |
| 119 | 270 | 06_安全与合规 | IAM Identity Center 与身份联合 | BCF | ADF | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 120 | 312 | 06_安全与合规 | 漏洞扫描与 Inspector | B | A | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 121 | 225 | 06_安全与合规 | IAM 最小权限与角色设计 | CE | AB | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 122 | 115 | 03_弹性云方案 | EC2 Auto Scaling | D | D | 正确 |  |  |  |  |  |
| 123 | 393 | 01_SDLC自动化 | CodeDeploy 部署与生命周期钩子 | C | C | 正确 |  |  |  |  |  |
| 124 | 210 | 04_监控与日志 | CloudWatch 代理与自定义指标 | AD | AD | 正确 |  |  |  |  |  |
| 125 | 471 | 05_事件响应 | EventBridge 事件驱动响应 | C | A | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 126 | 203 | 04_监控与日志 | CloudWatch Logs 与 Logs Insights | C | C | 正确 |  |  |  |  |  |
| 127 | 87 | 06_安全与合规 | IAM 最小权限与角色设计 | BD | BD | 正确 |  |  |  |  |  |
| 128 | 67 | 06_安全与合规 | 策略即代码与持续合规 | AE | AE | 正确 |  |  |  |  |  |
| 129 | 152 | 01_SDLC自动化 | CodeDeploy 与 Auto Scaling 组集成 | B | D | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 130 | 391 | 06_安全与合规 | IAM 最小权限与角色设计 | C | A | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 131 | 408 | 04_监控与日志 | X-Ray 与 OpenTelemetry | A | A | 正确 |  |  |  |  |  |
| 132 | 386 | 02_配置管理与IaC | Golden AMI 与 EC2 Image Builder | B | B | 正确 |  |  |  |  |  |
| 133 | 160 | 06_安全与合规 | IAM 最小权限与角色设计 | BE | BE | 正确 |  |  |  |  |  |
| 134 | 444 | 01_SDLC自动化 | ECS 部署控制器与断路器 | B | B | 正确 |  |  |  |  |  |
| 135 | 151 | 01_SDLC自动化 | Elastic Beanstalk 部署策略 | D | D | 正确 |  |  |  |  |  |
| 136 | 38 | 03_弹性云方案 | SQS 与 SNS 队列背压 | C | C | 正确 |  |  |  |  |  |
| 137 | 214 | 03_弹性云方案 | CloudFront 源组故障转移 | B | B | 正确 | 是 |  |  |  |  |
| 138 | 36 | 03_弹性云方案 | S3 跨区域复制与多区域接入点 | ADE | ADE | 正确 |  |  |  |  |  |
| 139 | 3 | 01_SDLC自动化 | CodeDeploy 部署与生命周期钩子 | B | B | 正确 | 是 |  |  |  |  |
| 140 | 199 | 01_SDLC自动化 | CodeArtifact 制品仓库 | BD | BD | 正确 | 是 |  |  |  |  |
| 141 | 162 | 03_弹性云方案 | ECS 与 EKS 容器弹性 | A | B | 错误 | 是 |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 142 | 397 | 01_SDLC自动化 | CodePipeline 流水线编排 | C | D | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 143 | 460 | 01_SDLC自动化 | CodeDeploy 部署与生命周期钩子 | B | B | 正确 | 是 |  |  |  |  |
| 144 | 61 | 06_安全与合规 | IAM 最小权限与角色设计 | C | D | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 145 | 18 | 03_弹性云方案 | 负载均衡跨区与后端故障恢复 | D | D | 正确 |  |  |  |  |  |
| 146 | 104 | 06_安全与合规 | IAM 最小权限与角色设计 | D | D | 正确 | 是 |  |  |  |  |
| 147 | 14 | 01_SDLC自动化 | SAM 与 Lambda 别名渐进部署 | A | A | 正确 |  |  |  |  |  |
| 148 | 302 | 06_安全与合规 | IAM 最小权限与角色设计 | D | B | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 149 | 77 | 01_SDLC自动化 | CodeDeploy 部署与生命周期钩子 | B | C | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 150 | 111 | 02_配置管理与IaC | 变更集与嵌套栈 | D | D | 正确 |  |  |  |  |  |
| 151 | 253 | 06_安全与合规 | 策略即代码与持续合规 | D | D | 正确 | 是 |  |  |  |  |
| 152 | 307 | 03_弹性云方案 | AWS Backup 跨区域跨账户备份 | D | D | 正确 | 是 |  |  |  |  |
| 153 | 256 | 01_SDLC自动化 | SAM 与 Lambda 别名渐进部署 | BE | CE | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 154 | 410 | 01_SDLC自动化 | CodePipeline 流水线编排 | C | A | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 155 | 413 | 06_安全与合规 | IAM 最小权限与角色设计 | ADF | ABC | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 156 | 49 | 03_弹性云方案 | Aurora 与 DynamoDB 数据层弹性 | C | C | 正确 |  |  |  |  |  |
| 157 | 258 | 05_事件响应 | Run Command 与 Session Manager | C | C | 正确 | 是 |  |  |  |  |
| 158 | 79 | 05_事件响应 | 告警到工单与聊天自动化 | A | B | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 159 | 114 | 05_事件响应 | Config 规则自动修复 | B | B | 正确 |  |  |  |  |  |
| 160 | 478 | 04_监控与日志 | 实时日志处理管道 | ADE | BDF | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 161 | 172 | 06_安全与合规 | KMS 与 ACM 加密管理 | AE | AE | 正确 | 是 |  |  |  |  |
| 162 | 274 | 03_弹性云方案 | 负载均衡跨区与后端故障恢复 | D | B | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 163 | 390 | 01_SDLC自动化 | CodeArtifact 制品仓库 | A | B | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 164 | 374 | 01_SDLC自动化 | CodeArtifact 制品仓库 | C | A | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 165 | 169 | 06_安全与合规 | Macie 敏感数据发现 | AE | AD | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 166 | 142 | 02_配置管理与IaC | CloudFormation StackSets | C | C | 正确 |  |  |  |  |  |
| 167 | 263 | 01_SDLC自动化 | CodeDeploy 部署与生命周期钩子 | B | B | 正确 | 是 |  |  |  |  |
| 168 | 240 | 03_弹性云方案 | 多可用区与多区域架构 | C | C | 正确 |  |  |  |  |  |
| 169 | 414 | 05_事件响应 | 自愈与故障转移 | A | C | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 170 | 204 | 01_SDLC自动化 | CodeDeploy 部署与生命周期钩子 | C | A | 错误 | 是 |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 171 | 430 | 03_弹性云方案 | Route 53 路由策略与区域切换 | A | A | 正确 |  |  |  |  |  |
| 172 | 52 | 06_安全与合规 | 策略即代码与持续合规 | A | B | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 173 | 332 | 05_事件响应 | ECS 与 EKS 故障排查 | D | B | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 174 | 155 | 01_SDLC自动化 | CodeDeploy 部署与生命周期钩子 | C | B | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 175 | 446 | 01_SDLC自动化 | Amazon ECR 容器镜像仓库 | B | B | 正确 | 是 |  |  |  |  |
| 176 | 12 | 03_弹性云方案 | 无服务器弹性与异步调用 | AD | AD | 正确 |  |  |  |  |  |
| 177 | 404 | 03_弹性云方案 | S3 跨区域复制与多区域接入点 | ACF | ABC | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 178 | 327 | 01_SDLC自动化 | CodePipeline 流水线编排 | BD | BD | 正确 |  |  |  |  |  |
| 179 | 400 | 03_弹性云方案 | S3 跨区域复制与多区域接入点 | CEF | ACE | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 180 | 90 | 01_SDLC自动化 | CodePipeline 流水线编排 | B | A | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 181 | 89 | 06_安全与合规 | S3 数据保护与公开访问控制 | BD | BD | 正确 | 是 |  |  |  |  |
| 182 | 213 | 03_弹性云方案 | S3 跨区域复制与多区域接入点 | A | D | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 183 | 257 | 06_安全与合规 | 漏洞扫描与 Inspector | A | A | 正确 | 是 |  |  |  |  |
| 184 | 218 | 06_安全与合规 | IAM 最小权限与角色设计 | B | B | 正确 |  |  |  |  |  |
| 185 | 168 | 03_弹性云方案 | 无服务器弹性与异步调用 | D | C | 错误 | 是 |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 186 | 47 | 06_安全与合规 | 补丁基线与 Patch Manager | ACF | ABF | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 187 | 247 | 06_安全与合规 | 跨账户访问与信任策略 | B | A | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 188 | 46 | 01_SDLC自动化 | CodeDeploy 部署与生命周期钩子 | B | D | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 189 | 281 | 04_监控与日志 | 集中日志与跨账户归档 | D | D | 正确 |  |  |  |  |  |
| 190 | 464 | 01_SDLC自动化 | 跨账户流水线与审批门禁 | D | B | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 191 | 235 | 02_配置管理与IaC | CloudFormation 自定义资源、宏与模块 | D | B | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 192 | 437 | 01_SDLC自动化 | CodeDeploy 部署与生命周期钩子 | BC | BC | 正确 | 是 |  |  |  |  |
| 193 | 468 | 01_SDLC自动化 | CodeArtifact 制品仓库 | D | A | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 194 | 198 | 02_配置管理与IaC | Organizations 与 Control Tower 账户工厂 | A | A | 正确 |  |  |  |  |  |
| 195 | 405 | 01_SDLC自动化 | 流水线自动化测试分层 | A | A | 正确 | 是 |  |  |  |  |
| 196 | 118 | 06_安全与合规 | 补丁基线与 Patch Manager | CDE | CEF | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 197 | 441 | 01_SDLC自动化 | CodeBuild 构建与测试自动化 | A | A | 正确 | 是 |  |  |  |  |
| 198 | 359 | 03_弹性云方案 | 负载均衡跨区与后端故障恢复 | D | A | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 199 | 62 | 04_监控与日志 | 实时日志处理管道 | C | D | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 200 | 367 | 01_SDLC自动化 | CodeBuild 构建与测试自动化 | B | B | 正确 | 是 |  |  |  |  |
| 201 | 315 | 01_SDLC自动化 | 流水线自动化测试分层 | B | B | 正确 |  |  |  |  |  |
| 202 | 250 | 02_配置管理与IaC | Golden AMI 与 EC2 Image Builder | B | C | 错误 | 是 |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 203 | 275 | 04_监控与日志 | 实时日志处理管道 | D | D | 正确 |  |  |  |  |  |
| 204 | 31 | 04_监控与日志 | 实时日志处理管道 | A | A | 正确 |  |  |  |  |  |
| 205 | 150 | 01_SDLC自动化 | CodePipeline 流水线编排 | C | C | 正确 |  |  |  |  |  |
| 206 | 469 | 05_事件响应 | 安全事件响应 | A | A | 正确 | 是 |  |  |  |  |
| 207 | 352 | 02_配置管理与IaC | CloudFormation 自定义资源、宏与模块 | C | C | 正确 | 是 |  |  |  |  |
| 208 | 401 | 04_监控与日志 | X-Ray 与 OpenTelemetry | B | B | 正确 |  |  |  |  |  |
| 209 | 76 | 06_安全与合规 | S3 数据保护与公开访问控制 | B | D | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 210 | 192 | 01_SDLC自动化 | CodePipeline 流水线编排 | B | B | 正确 |  |  |  |  |  |
| 211 | 58 | 01_SDLC自动化 | 基础设施变更流水线与回滚 | AE | AD | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 212 | 273 | 02_配置管理与IaC | IaC 测试与合规校验 | AD | AD | 正确 |  |  |  |  |  |
| 213 | 419 | 02_配置管理与IaC | AWS CDK 与 CDK Pipelines | C | C | 正确 | 是 |  |  |  |  |
| 214 | 65 | 03_弹性云方案 | 多可用区与多区域架构 | CDF | CDF | 正确 |  |  |  |  |  |
| 215 | 148 | 05_事件响应 | Kinesis 事件流处理 | B | B | 正确 |  |  |  |  |  |
| 216 | 170 | 06_安全与合规 | Security Hub 多账户集中与自动化 | BE | BC | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 217 | 159 | 02_配置管理与IaC | CloudFormation 自定义资源、宏与模块 | C | A | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 218 | 448 | 03_弹性云方案 | Aurora 与 DynamoDB 数据层弹性 | B | B | 正确 |  |  |  |  |  |
| 219 | 450 | 06_安全与合规 | Macie 敏感数据发现 | B | B | 正确 | 是 |  |  |  |  |
| 220 | 232 | 06_安全与合规 | 漏洞扫描与 Inspector | BD | BD | 正确 |  |  |  |  |  |
| 221 | 157 | 03_弹性云方案 | 负载均衡跨区与后端故障恢复 | BE | AE | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 222 | 81 | 04_监控与日志 | 日志保留导出与成本优化 | BD | BD | 正确 |  |  |  |  |  |
| 223 | 283 | 01_SDLC自动化 | Amazon ECR 容器镜像仓库 | C | C | 正确 | 是 |  |  |  |  |
| 224 | 239 | 06_安全与合规 | KMS 与 ACM 加密管理 | A | B | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 225 | 228 | 05_事件响应 | Config 规则自动修复 | C | A | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 226 | 191 | 04_监控与日志 | CloudWatch Logs 与 Logs Insights | D | A | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 227 | 427 | 02_配置管理与IaC | CloudFormation 模板与栈 | A | A | 正确 |  |  |  |  |  |
| 228 | 288 | 04_监控与日志 | CloudWatch 告警与复合告警 | A | B | 错误 | 是 |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 229 | 106 | 01_SDLC自动化 | 源码仓库与 CodeConnections 集成 | D | A | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 230 | 463 | 01_SDLC自动化 | 跨账户流水线与审批门禁 | BEF | ADF | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 231 | 454 | 05_事件响应 | ECS 与 EKS 故障排查 | A | A | 正确 | 是 |  |  |  |  |
| 232 | 472 | 03_弹性云方案 | 缓存与 CDN 加速 | B | B | 正确 |  |  |  |  |  |
| 233 | 234 | 04_监控与日志 | SLI SLO 与业务指标监控 | B | B | 正确 |  |  |  |  |  |
| 234 | 316 | 04_监控与日志 | CloudWatch Logs 与 Logs Insights | B | B | 正确 |  |  |  |  |  |
| 235 | 406 | 04_监控与日志 | 日志保留导出与成本优化 | D | D | 正确 |  |  |  |  |  |
| 236 | 125 | 06_安全与合规 | 跨账户访问与信任策略 | C | A | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 237 | 39 | 02_配置管理与IaC | Service Catalog 自助交付 | C | D | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 238 | 350 | 03_弹性云方案 | 缓存与 CDN 加速 | B | B | 正确 | 是 |  |  |  |  |
| 239 | 230 | 04_监控与日志 | CloudTrail 与组织跟踪 | ACF | CEF | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 240 | 479 | 04_监控与日志 | 日志保留导出与成本优化 | A | C | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 241 | 103 | 04_监控与日志 | CloudWatch Logs 与 Logs Insights | B | B | 正确 |  |  |  |  |  |
| 242 | 300 | 04_监控与日志 | CloudWatch 代理与自定义指标 | A | C | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 243 | 141 | 04_监控与日志 | CloudWatch 告警与复合告警 | D | B | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 244 | 182 | 05_事件响应 | Trusted Advisor 与服务配额监控 | C | B | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 245 | 154 | 02_配置管理与IaC | Golden AMI 与 EC2 Image Builder | B | B | 正确 |  |  |  |  |  |
| 246 | 292 | 06_安全与合规 | IAM 最小权限与角色设计 | A | A | 正确 |  |  |  |  |  |
| 247 | 147 | 06_安全与合规 | 跨账户访问与信任策略 | C | C | 正确 |  |  |  |  |  |
| 248 | 364 | 01_SDLC自动化 | 流水线自动化测试分层 | A | D | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 249 | 387 | 03_弹性云方案 | 多可用区与多区域架构 | ACE | ACE | 正确 |  |  |  |  |  |
| 250 | 438 | 04_监控与日志 | CloudWatch Logs 与 Logs Insights | B | B | 正确 |  |  |  |  |  |
| 251 | 440 | 01_SDLC自动化 | CodeDeploy 部署与生命周期钩子 | D | D | 正确 |  |  |  |  |  |
| 252 | 23 | 01_SDLC自动化 | CodePipeline 流水线编排 | CE | CE | 正确 | 是 |  |  |  |  |
| 253 | 16 | 01_SDLC自动化 | 源码仓库与 CodeConnections 集成 | B | A | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 254 | 388 | 03_弹性云方案 | Route 53 路由策略与区域切换 | A | A | 正确 |  |  |  |  |  |
| 255 | 421 | 03_弹性云方案 | 缓存与 CDN 加速 | A | B | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 256 | 305 | 05_事件响应 | EventBridge 事件驱动响应 | B | C | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 257 | 416 | 04_监控与日志 | 健康检查与合成监控 | D | D | 正确 |  |  |  |  |  |
| 258 | 69 | 01_SDLC自动化 | 源码仓库与 CodeConnections 集成 | D | B | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 259 | 43 | 04_监控与日志 | X-Ray 与 OpenTelemetry | CE | AC | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 260 | 432 | 05_事件响应 | 安全事件响应 | AE | BE | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 261 | 156 | 01_SDLC自动化 | Git 分支策略与 Trunk-based 开发 | A | A | 正确 |  |  |  |  |  |
| 262 | 112 | 02_配置管理与IaC | UpdatePolicy 与 Auto Scaling 组更新 | D | A | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 263 | 80 | 02_配置管理与IaC | cfn-init 与 cfn-signal 实例引导 | C | D | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 264 | 375 | 03_弹性云方案 | 故障隔离与混沌工程 | A | C | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 265 | 341 | 04_监控与日志 | CloudWatch 指标流 | D | A | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 266 | 355 | 04_监控与日志 | 日志加密与敏感数据保护 | A | A | 正确 |  |  |  |  |  |
| 267 | 243 | 04_监控与日志 | 跨账户可观测性与仪表盘 | ACE | ACE | 正确 |  |  |  |  |  |
| 268 | 73 | 05_事件响应 | Auto Scaling 活动与生命周期排查 | C | A | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 269 | 265 | 05_事件响应 | Lambda 与 Step Functions 修复编排 | C | D | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 270 | 433 | 06_安全与合规 | Secrets Manager 凭证轮换 | A | D | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 271 | 15 | 06_安全与合规 | 安全组与网络 ACL 设计 | C | C | 正确 |  |  |  |  |  |
| 272 | 320 | 06_安全与合规 | 审计与取证 | B | C | 错误 |  |  |  | 旧错题(132) | 见总手册 Part 4.3 逐题解析 |
| 273 | 260 | 02_配置管理与IaC | 变更集与嵌套栈 | A | A | 正确 |  | 是 |  |  |  |
| 274 | 222 | 02_配置管理与IaC | Organizations 与 Control Tower 账户工厂 | C | B | 错误 |  | 是 | 是 | 新增(104) | C 用 StackSets 部署 Config 规则不提供预防性控制；A、D 同样只覆盖单一类型控制，不满足“预防 + 检测”组合。 |
| 275 | 153 | 06_安全与合规 | 策略即代码与持续合规 | C | B | 错误 |  | 是 | 是 | 新增(104) | D 中“给 EC2 实例的 IAM role 加 deny associate-address 权限即可阻止开发者操作”不成立（实例角色只限制实例上的 API 调用）；C 的“没有权限”不能替代 Deny 策略。 |
| 276 | 209 | 06_安全与合规 | IAM 最小权限与角色设计 | B | B | 正确 |  | 是 |  |  |  |
| 277 | 268 | 04_监控与日志 | 容器可观测性与托管 Prometheus | ACF | ACE | 错误 |  | 是 | 是 | 新增(104) | F 用节点级指标回答应用级需求（指标存在但粒度不对）；D 把 ADOT 说成收集 performance logs，且不能产出题目要的 CloudWatch 内存指标。 |
| 278 | 251 | 02_配置管理与IaC | Systems Manager Automation 与 State Manager | B | A | 错误 |  | 是 | 是 | 新增(104) | C 中“把 Inspector findings 关联到 Systems Manager document”不是 Inspector 的用法；D 中“把 Systems Manager Inventory 与 document 关联自动安装”不存在。Inspector/Inventory 都不是软件安装机制。 |
| 279 | 102 | 05_事件响应 | 安全事件响应 | D | A | 错误 |  | 是 | 是 | 新增(104) | C、D 的“用 SCP 为每个账户启用 VPC Flow Logs”不成立（SCP 是权限护栏，不部署或启用服务）；D 的 “CloudTrail administrator account” 概念不存在。 |
| 280 | 310 | 01_SDLC自动化 | CodePipeline 流水线编排 | DE | CE | 错误 |  | 是 | 是 | 新增(104) | D 误把 S3 CRR 当成 CodePipeline 跨区域工件机制（CodePipeline 需要目标区域的 artifact store 桶，CRR 不是）；A 默认“跨区域 S3 地址可直接部署”不成立。 |
| 281 | 365 | 03_弹性云方案 | 数据库故障转移与切换演练 | C | D | 错误 |  | 是 | 是 | 新增(104) | B 的“用 EBS Multi-Attach 让多个 AZ 的 EC2 共用同一 EBS 卷”不存在（仅 io1/io2 且同 AZ）；C 的“read replica 做自动故障转移、ALB 分发到 read replica”不符合 RDS 实际行为；A 用 Route 53 health checks 为 DynamoDB global tables 做自动故障转移也不成立。 |
| 282 | 277 | 03_弹性云方案 | 多可用区与多区域架构 | BDE | BDE | 正确 |  | 是 |  |  |  |
| 283 | 223 | 01_SDLC自动化 | 源码仓库与 CodeConnections 集成 | D | A | 错误 |  | 是 | 是 | 新增(104) | CodeCommit 的 tag-resource 只是资源标签而非 Git tag，不存在通过 AWS CLI 创建 Git tag 的 API；AWS CLI 也不能直接复制仓库代码，需 git clone。 |
| 284 | 206 | 02_配置管理与IaC | CloudFormation Hooks 与主动控制 | A | B | 错误 |  | 是 | 是 | 新增(104) | A 的 SCP 条件针对 PutObject 加密头，不会强制桶创建时使用 KMS；C 的 detective controls 不具备创建时阻断能力。 |
| 285 | 126 | 04_监控与日志 | CloudWatch Logs 与 Logs Insights | B | B | 正确 |  | 是 |  |  |  |
| 286 | 244 | 05_事件响应 | ECS 与 EKS 故障排查 | BCE | BCE | 正确 |  | 是 |  |  |  |
| 287 | 343 | 01_SDLC自动化 | CodeArtifact 制品仓库 | D | D | 正确 | 是 | 是 |  |  |  |
| 288 | 165 | 05_事件响应 | Auto Scaling 活动与生命周期排查 | BDE | ABE | 错误 |  | 是 | 是 | 新增(104) | 无（D 并非虚构概念，只是仍引用不存在的 AMI ID，无法满足需求）。 |
| 289 | 24 | 05_事件响应 | 自愈与故障转移 | D | B | 错误 |  | 是 | 是 | 新增(104) | A、C 的“S3 event notification 推送到 EC2 实例”不存在（目标只有 SNS/SQS/Lambda/EventBridge）；D 把 UserData 当作每次重启都执行，与 EC2 实际行为相反。 |
| 290 | 6 | 06_安全与合规 | KMS 与 ACM 加密管理 | ACF | ADF | 错误 |  | 是 | 是 | 新增(104) | C 中跨账户使用 KMS key 必须先由 key policy 授权目标账户（CreateGrant/Decrypt），不能只靠源账户单方面建 grant；B 的默认 EBS 加密密钥（如 AWS 托管 key）不可用于跨账户解密共享 AMI。 |
| 291 | 384 | 06_安全与合规 | Macie 敏感数据发现 | A | A | 正确 |  | 是 |  |  |  |
| 292 | 143 | 01_SDLC自动化 | CodeDeploy 部署与生命周期钩子 | C | C | 正确 |  | 是 |  |  |  |
| 293 | 252 | 06_安全与合规 | 漏洞扫描与 Inspector | BD | BD | 正确 |  | 是 |  |  |  |
| 294 | 425 | 01_SDLC自动化 | Amazon ECR 容器镜像仓库 | B | B | 正确 |  | 是 |  |  |  |
| 295 | 314 | 05_事件响应 | AWS Health 事件集成 | A | A | 正确 |  | 是 |  |  |  |
| 296 | 138 | 06_安全与合规 | KMS 与 ACM 加密管理 | AD | BD | 错误 |  | 是 | 是 | 新增(104) | A 与 KMS 实际行为相反（AWS 托管密钥的密钥策略不可修改）；E 会导致功能不可用。 |
| 297 | 136 | 01_SDLC自动化 | 流水线自动化测试分层 | D | A | 错误 |  | 是 | 是 | 新增(104) | C 中的“Update requires: Replacement property”只是 CloudFormation 文档的标注，并非可编写的配置属性；D 的 failover 只切换可用性，不会撤销已执行的数据库变更。 |
| 298 | 347 | 02_配置管理与IaC | 配置漂移检测与治理 | A | A | 正确 |  | 是 |  |  |  |
| 299 | 176 | 06_安全与合规 | IAM 最小权限与角色设计 | B | B | 正确 |  | 是 |  |  |  |
| 300 | 2 | 03_弹性云方案 | Application Auto Scaling 与 Lambda 并发 | C | C | 正确 |  | 是 |  |  |  |
| 301 | 179 | 01_SDLC自动化 | Elastic Beanstalk 部署策略 | BCF | BCE | 错误 |  | 是 | 是 | 新增(104) | 无（F 的 rolling 是真实策略，只是 EB 的 rolling 部署不支持回滚，需重新部署）。 |
| 302 | 9 | 06_安全与合规 | 策略即代码与持续合规 | B | C | 错误 | 是 | 是 | 是 | 新增(104) | A、D 的“KMS/Security Hub 在密钥超过 90 天时发布到 SNS”均无此功能；B 的 Trusted Advisor 无此检查项。 |
| 303 | 197 | 06_安全与合规 | IAM Identity Center 与身份联合 | ACE | BDE | 错误 |  | 是 | 是 | 新增(104) | A 与 Identity Center 实际行为相反（不支持 OIDC-only IdP）；C 的 `sts.amazonaws.com:aud` 条件键不存在；F 的 GetFederationToken 不适用于 OIDC 联合。 |
| 304 | 60 | 06_安全与合规 | 审计与取证 | B | B | 正确 |  | 是 |  |  |  |
| 305 | 361 | 01_SDLC自动化 | CodeArtifact 制品仓库 | D | A | 错误 |  | 是 | 是 | 新增(104) | C 用 appspec.yaml 配置 CodeBuild 构建属概念错误；C/D 把 CodeCommit 当作 NPM 私有仓库源（CodeCommit 非 npm registry，不支持 npm registry 协议）。 |
| 306 | 75 | 02_配置管理与IaC | Parameter Store 与 Secrets Manager | B | B | 正确 |  | 是 |  |  |  |
| 307 | 261 | 06_安全与合规 | IAM 最小权限与角色设计 | D | D | 正确 | 是 | 是 |  |  |  |
| 308 | 420 | 03_弹性云方案 | Application Auto Scaling 与 Lambda 并发 | A | A | 正确 |  | 是 |  |  |  |
| 309 | 379 | 01_SDLC自动化 | 流水线自动化测试分层 | C | C | 正确 |  | 是 |  |  |  |
| 310 | 458 | 01_SDLC自动化 | CodeDeploy 与 Auto Scaling 组集成 | C | D | 错误 |  | 是 | 是 | 新增(104) | A 的 resource type `applications` 不存在（应为 `instance`）；C 的“CodeDeploy deployment group tag specification”不存在；B 误以为 AMI 标签会传给实例。 |
| 311 | 407 | 04_监控与日志 | CloudTrail 与组织跟踪 | C | C | 正确 |  | 是 |  |  |  |
| 312 | 189 | 05_事件响应 | Config 规则自动修复 | C | C | 正确 |  | 是 |  |  |  |
| 313 | 167 | 05_事件响应 | EventBridge 事件驱动响应 | A | A | 正确 | 是 | 是 |  |  |  |
| 314 | 180 | 01_SDLC自动化 | 跨账户流水线与审批门禁 | AE | CE | 错误 |  | 是 | 是 | 新增(104) | A、B 描述的“CodePipeline 将 action 写入 CloudWatch Logs / 每阶段末写入 S3”配置项均不存在。 |
| 315 | 72 | 01_SDLC自动化 | CodePipeline 流水线编排 | B | B | 正确 |  | 是 |  |  |  |
| 316 | 88 | 02_配置管理与IaC | Systems Manager Automation 与 State Manager | B | A | 错误 |  | 是 | 是 | 新增(104) | D 用 UserData 实现“持续监听新增实例并更新所有节点”，与 UserData 只在首次启动运行的实际行为相反；B、C 依赖人工编辑提交。 |
| 317 | 328 | 03_弹性云方案 | 缓存与 CDN 加速 | D | D | 正确 |  | 是 |  |  |  |
| 318 | 477 | 03_弹性云方案 | ECS 与 EKS 容器弹性 | D | A | 错误 |  | 是 | 是 | 新增(104) | B 的 Fargate 无法选择操作系统/AMI；D 误以为 connection draining 能让任务优雅停止并阻止调度（它只管 LB 连接）；ASG 更新模板应使用 instance refresh 而非 blue/green。 |
| 319 | 335 | 03_弹性云方案 | ECS 与 EKS 容器弹性 | B | B | 正确 |  | 是 |  |  |  |
| 320 | 360 | 01_SDLC自动化 | 源码仓库与 CodeConnections 集成 | D | D | 正确 | 是 | 是 |  |  |  |
| 321 | 311 | 02_配置管理与IaC | AWS CDK 与 CDK Pipelines | B | B | 正确 | 是 | 是 |  |  |  |
| 322 | 227 | 02_配置管理与IaC | Organizations 与 Control Tower 账户工厂 | A | A | 正确 |  | 是 |  |  |  |
| 323 | 117 | 04_监控与日志 | 日志保留导出与成本优化 | BCE | BCE | 正确 |  | 是 |  |  |  |
| 324 | 417 | 04_监控与日志 | 集中日志与跨账户归档 | D | A | 错误 |  | 是 | 是 | 新增(104) | B 误以为中央账户订阅可收集其他账户日志（subscription filter 作用于本账户 log group），且 ARN 存 Parameter Store 没有投递作用；C 的复杂自建链路不满足最小运营开销。 |
| 325 | 371 | 04_监控与日志 | 日志保留导出与成本优化 | B | A | 错误 |  | 是 | 是 | 新增(104) | B 把 Logs Insights 当作成本/数据量分析工具（不返回摄取字节数和费用）；C 误以为 Cost Explorer 能按 log group 细分成本；D 的 CloudTrail 事件不含数据量信息。 |
| 326 | 461 | 03_弹性云方案 | Application Auto Scaling 与 Lambda 并发 | AD | AB | 错误 |  | 是 | 是 | 新增(104) | C 误把 reserved concurrency 当预热（provisioned concurrency 才是）；D 的 VPC 部署只会增加冷启动/网络开销；E 的 Lambda layer 不改善延迟。 |
| 327 | 51 | 02_配置管理与IaC | 变更集与嵌套栈 | B | C | 错误 |  | 是 | 是 | 新增(104) | A 的 StackSets “Count 参数”不存在；B、D 的“Fn::ImportValue 用于 Parameters 段”不符合 CloudFormation 语法。 |
| 328 | 57 | 03_弹性云方案 | Route 53 路由策略与区域切换 | A | A | 正确 |  | 是 |  |  |  |
| 329 | 402 | 06_安全与合规 | IAM 最小权限与角色设计 | B | D | 错误 |  | 是 | 是 | 新增(104) | B 误解 SCP Allow 的作用并写错条件键名（`lambd:Vpclds` → `lambda:VpcIds`）；A 假设 Control Tower 存在可定制的 Lambda VPC proactive control；C 把事后检测当作“确保只能部署”的预防手段。 |
| 330 | 134 | 06_安全与合规 | IAM 最小权限与角色设计 | B | B | 正确 |  | 是 |  |  |  |
| 331 | 324 | 01_SDLC自动化 | Amazon ECR 容器镜像仓库 | A | A | 正确 |  | 是 |  |  |  |
| 332 | 422 | 01_SDLC自动化 | CodeDeploy 部署与生命周期钩子 | D | D | 正确 |  | 是 |  |  |  |
| 333 | 59 | 01_SDLC自动化 | 蓝绿金丝雀滚动与全量部署 | C | C | 正确 |  | 是 |  |  |  |
| 334 | 201 | 03_弹性云方案 | Application Auto Scaling 与 Lambda 并发 | BE | BCE | 错误 |  | 是 | 是 | 新增(104) | D 与 Lambda 实际行为相反（handler 外的 init 阶段才可跨调用复用连接/包）。 |
| 335 | 245 | 06_安全与合规 | 跨账户访问与信任策略 | AD | BD | 错误 |  | 是 | 是 | 新增(104) | E 与 EFS 实际行为相反（TLS 需 amazon-efs-utils）；A 的 AmazonElasticFileSystemFullAccess 违反最小权限，且每设备 IAM 用户+AK 不是推荐的最小权限方案。 |
| 336 | 295 | 05_事件响应 | Config 规则自动修复 | B | B | 正确 |  | 是 |  |  |  |
| 337 | 105 | 02_配置管理与IaC | CloudFormation 自定义资源、宏与模块 | C | B | 错误 |  | 是 | 是 | 新增(104) | C 把根因归到并不必需的 UpdateStack 权限；A 误以为代码退出即等于自定义资源完成。 |
| 338 | 185 | 04_监控与日志 | CloudWatch Logs 与 Logs Insights | A | A | 正确 |  | 是 |  |  |  |
| 339 | 56 | 01_SDLC自动化 | 跨账户流水线与审批门禁 | AE | AE | 正确 |  | 是 |  |  |  |
| 340 | 183 | 03_弹性云方案 | ECS 与 EKS 容器弹性 | B | B | 正确 | 是 | 是 |  |  |  |
| 341 | 85 | 01_SDLC自动化 | CodeDeploy 部署与生命周期钩子 | C | C | 正确 |  | 是 |  |  |  |
| 342 | 127 | 01_SDLC自动化 | 基础设施变更流水线与回滚 | BE | CD | 错误 |  | 是 | 是 | 新增(104) | B 声称用 drift detection“自动恢复资源”，不存在这种修复能力；E 与 CloudFormation 实际行为相反（该状态禁止普通更新）。 |
| 343 | 354 | 04_监控与日志 | CloudTrail 与组织跟踪 | D | A | 错误 |  | 是 | 是 | 新增(104) | D 误以为默认 trail 就能记录 S3 对象级调用（对象级需显式开启 data events）；B 的 S3 访问日志不是 API 审计日志。 |
| 344 | 193 | 06_安全与合规 | 策略即代码与持续合规 | C | C | 正确 |  | 是 |  |  |  |
| 345 | 28 | 03_弹性云方案 | EC2 Auto Scaling | C | D | 错误 |  | 是 | 是 | 新增(104) | C 的“用 CloudWatch subscription filter 匹配 EC2 事件”“事件触发 CloudWatch agent”均不存在；B 的 Config 规则名不存在；A 状态用错。 |
| 346 | 415 | 06_安全与合规 | 补丁基线与 Patch Manager | A | A | 正确 |  | 是 |  |  |  |
| 347 | 431 | 05_事件响应 | ECS 与 EKS 故障排查 | A | C | 错误 |  | 是 | 是 | 新增(104) | A 把“ECS infrastructure IAM role”当作 awslogs 权限来源（EC2 启动类型用的是 container instance role）；B 的 non-blocking 模式与权限无关；D 方向相反（false 要求日志组已存在）。 |
| 348 | 161 | 05_事件响应 | 安全事件响应 | A | A | 正确 |  | 是 |  |  |  |
| 349 | 337 | 05_事件响应 | Lambda 与 Step Functions 修复编排 | D | AD | 错误 |  | 是 | 是 | 新增(104) | B 的 Synchronous Express 工作流不能被 S3/EventBridge 事件异步触发；Map 状态不适用于“同时执行多个不同任务”（应用 Parallel）。 |
| 350 | 267 | 03_弹性云方案 | EC2 Auto Scaling | CD | BD | 错误 |  | 是 | 是 | 新增(104) | E 的“预定义内存利用率指标类型”不存在（EC2 默认不提供内存指标）；A 用 Spot 承载不可中断负载违背要求。 |
| 351 | 462 | 03_弹性云方案 | 缓存与 CDN 加速 | A | D | 错误 |  | 是 | 是 | 新增(104) | C 编造了“CloudFront 分发的 identity-based policy”（CloudFront 无此请求访问控制机制）；A 的 VPC Flow Logs 不能拦截，也不覆盖 API Gateway 公网端点；B 的 WAF 无法阻止绕过 CloudFront 的直连。 |
| 352 | 55 | 04_监控与日志 | CloudWatch Logs 与 Logs Insights | A | A | 正确 |  | 是 |  |  |  |
| 353 | 280 | 06_安全与合规 | IAM 最小权限与角色设计 | B | B | 正确 |  | 是 |  |  |  |
| 354 | 380 | 04_监控与日志 | CloudWatch Logs 与 Logs Insights | C | C | 正确 |  | 是 |  |  |  |
| 355 | 394 | 05_事件响应 | 根因分析与故障定位 | AC | AB | 错误 |  | 是 | 是 | 新增(104) | E 的“Configure Amazon Athena to send … when anomalies are identified”不成立（Athena 不做异常检测、不会自动发 SNS）；C/D 的 Athena/QuickSight 不提供异常检测和推荐修复操作。 |
| 356 | 423 | 05_事件响应 | 安全事件响应 | B | B | 正确 |  | 是 |  |  |  |
| 357 | 32 | 04_监控与日志 | 实时日志处理管道 | BDF | BDF | 正确 |  | 是 |  |  |  |
| 358 | 140 | 01_SDLC自动化 | CodePipeline 流水线编排 | C | A | 错误 |  | 是 | 是 | 新增(104) | C 中“为 pipeline stage 配置 CloudWatch alarm action”这一配置不存在；D 中 CloudWatch agent 向 Route 53 health check 上报状态、CloudWatch alarm action 直接使 pipeline 出错退出均不存在。 |
| 359 | 426 | 04_监控与日志 | CloudWatch 代理与自定义指标 | D | A | 错误 |  | 是 | 是 | 新增(104) | D 把 Logs Insights 当作指标提取/发布服务（它只做查询，不生成指标）；B 的“用 CloudWatch agent 转发 Prometheus 指标”不是 CloudWatch agent 的能力；C 的轮询无法测量真实响应时间/查询延迟。 |
| 360 | 455 | 01_SDLC自动化 | ECS 部署控制器与断路器 | D | C | 错误 |  | 是 | 是 | 新增(104) | D 误认为可直接对 rolling update（ECS deployment controller）服务套用 CodeDeploy；A 的运行时指标告警不能检测任务启动失败；B 需自研回滚 Lambda。 |
| 361 | 91 | 01_SDLC自动化 | CodeDeploy 部署与生命周期钩子 | A | A | 正确 |  | 是 |  |  |  |
| 362 | 259 | 06_安全与合规 | IAM 最小权限与角色设计 | ACE | ADF | 错误 |  | 是 | 是 | 新增(104) | E/B 与“只有 CloudFormation 能使用角色”相反；另注意不存在 `iam:AssumeRole` 这个 IAM 动作，信任策略应写 `sts:AssumeRole`（D 的含义即 sts:AssumeRole）。 |
| 363 | 428 | 03_弹性云方案 | ECS 与 EKS 容器弹性 | D | A | 错误 |  | 是 | 是 | 新增(104) | B 误以为 EKS Auto Mode 自动升级集群版本（Auto Mode 负责节点/计算自动化，不负责控制面版本自动升级）；C 的 eksctl 不是 AWS 官方 CLI 命令；D 的 IaC 不会自动触发升级。 |
| 364 | 30 | 06_安全与合规 | 策略即代码与持续合规 | C | C | 正确 |  | 是 |  |  |  |
| 365 | 299 | 01_SDLC自动化 | 流水线自动化测试分层 | B | A | 错误 |  | 是 | 是 | 新增(104) | B 用 Inspector 扫源码（服务用途不符）；C/D 中“把 DevOps Guru / CodeGuru Security 作为 CodePipeline action provider”不存在。 |
| 366 | 418 | 02_配置管理与IaC | Parameter Store 与 Secrets Manager | ABE | AEF | 错误 |  | 是 | 是 | 新增(104) | C 的 standard tier 参数不可共享（只有 advanced 支持 RAM）；D 的 AWS managed key 无法跨账户授权解密；B 仅靠 IAM policy 引用他账户参数的 ARN 不足（缺 RAM share，资源访问需资源所在账户授权）。 |
| 367 | 34 | 01_SDLC自动化 | CodeDeploy 部署与生命周期钩子 | C | C | 正确 |  | 是 |  |  |  |
| 368 | 445 | 04_监控与日志 | 集中日志与跨账户归档 | C | D | 错误 |  | 是 | 是 | 新增(104) | B 的“Set the Kinesis data stream as the source for the S3 bucket”不是真实配置（S3 不能以 Kinesis 流为 source，Firehose 才是向 S3 投递的组件）；A 的 export task 非实时；account-level subscription filter 是真实功能。 |
| 369 | 95 | 01_SDLC自动化 | 基础设施变更流水线与回滚 | D | B | 错误 |  | 是 | 是 | 新增(104) | D 的 rollback-stack CLI 命令不存在；C 的 cancel-update-stack 适用状态与题目相反。 |
| 370 | 241 | 06_安全与合规 | Macie 敏感数据发现 | BE | AD | 错误 |  | 是 | 是 | 新增(104) | B 中“S3 replication 复制过程中由 Macie 脱敏”不成立（replication 不改对象内容）；C 中 Object Lambda 不修改存储数据；E 引用了未定义的 S3 Batch Operations 作业。 |
| 371 | 378 | 01_SDLC自动化 | 蓝绿金丝雀滚动与全量部署 | A | B | 错误 |  | 是 | 是 | 新增(104) | D 把 SSM 当作 Lambda/ECS 部署服务（无此原生部署控制器能力）；C 把 Step Functions 当作内置金丝雀/蓝绿工具；A 的 resource replacement 会造成中断。 |
| 372 | 326 | 06_安全与合规 | IAM 最小权限与角色设计 | A | A | 正确 | 是 | 是 |  |  |  |
| 373 | 45 | 05_事件响应 | 自愈与故障转移 | D | C | 错误 |  | 是 | 是 | 新增(104) | B 的“生命周期钩子 detach EBS 卷”不存在；D 把 Instance 状态检查/reboot 用于主机级 system 故障，与 CloudWatch/EC2 实际行为不符。 |
| 374 | 403 | 02_配置管理与IaC | AWS CDK 与 CDK Pipelines | C | B | 错误 |  | 是 | 是 | 新增(104) | A/C 的 `TagManager` 并非 CDK 公开的标签管理 API（正确为 `Tags` 类）；C/D 把 AWS Service Catalog product 当作 CDK construct 使用（Service Catalog 是产品治理/预配服务，product 不能直接在 CDK 代码中组合）。 |
| 375 | 473 | 05_事件响应 | ECS 与 EKS 故障排查 | CD | CE | 错误 |  | 是 | 是 | 新增(104) | A 误认为 ELB 健康检查失败会让 ECS 停任务（不会）；D 把 task role 当作启动任务所需角色（启动/拉镜像/日志用 execution role 或 instance role）；B 的权限问题不会表现为任务已启动后停止。 |
| 376 | 466 | 05_事件响应 | Run Command 与 Session Manager | C | D | 错误 |  | 是 | 是 | 新增(104) | B 的“把命令结果拷到 S3 每实例一个文件”不是补丁合规报告；A 的 SSM/EC2 VPC 端点不能满足 Patch Manager 访问 yum/Windows Update 补丁源（仍需经 NAT 出网）；D 的 DHMC 确实要求 IMDSv2。 |
| 377 | 296 | 06_安全与合规 | IAM Identity Center 与身份联合 | BCF | ADF | 错误 |  | 是 | 是 | 新增(104) | C 的“将管理账户移入 OU 并靠 SCP 拒绝”与 Organizations 实际行为相反（管理账户不能移入 OU，SCP 不限制管理账户）。 |
| 378 | 385 | 03_弹性云方案 | 数据库故障转移与切换演练 | A | A | 正确 |  | 是 |  |  |  |
| 379 | 53 | 06_安全与合规 | 漏洞扫描与 Inspector | ACD | ABE | 错误 |  | 是 | 是 | 新增(104) | C 的 assessment run 是 Inspector Classic 概念，Inspector v2 无此流程；F 把 EC2 当本地服务器用 activation 注册，实际应通过 instance profile。 |
| 380 | 188 | 01_SDLC自动化 | Amazon ECR 容器镜像仓库 | D | D | 正确 |  | 是 |  |  |  |
| 381 | 82 | 01_SDLC自动化 | SAM 与 Lambda 别名渐进部署 | BCF | BCF | 正确 |  | 是 |  |  |  |
| 382 | 297 | 03_弹性云方案 | 数据库故障转移与切换演练 | D | C | 错误 |  | 是 | 是 | 新增(104) | D 的“为 global database 配置 synchronous replication”不存在——Aurora 全球数据库跨 Region 复制本质为异步，没有同步复制开关，RPO 由参数控制。 |
| 383 | 459 | 03_弹性云方案 | Application Auto Scaling 与 Lambda 并发 | D | B | 错误 |  | 是 | 是 | 新增(104) | 无明显不存在的服务/API；错误在指标与策略不匹配：A 用内存、D 用 CPU 预测，均不反映 SQS 积压；C 定时扩展应对不了突发积压。 |
| 384 | 124 | 05_事件响应 | 告警到工单与聊天自动化 | B | B | 正确 |  | 是 |  |  |  |
| 385 | 100 | 05_事件响应 | Kinesis 事件流处理 | B | B | 正确 |  | 是 |  |  |  |
| 386 | 412 | 04_监控与日志 | 容器可观测性与托管 Prometheus | B | B | 正确 | 是 | 是 |  |  |  |
| 387 | 226 | 01_SDLC自动化 | CodeDeploy 与 Auto Scaling 组集成 | B | C | 错误 |  | 是 | 是 | 新增(104) | B 的 BeforeBlockTraffic 钩子执行时机错误（应为 BeforeAllowTraffic）；minimum healthy hosts 是 in-place 部署配置参数，不用于蓝绿。 |
| 388 | 97 | 06_安全与合规 | 漏洞扫描与 Inspector | D | D | 正确 |  | 是 |  |  |  |
| 389 | 116 | 01_SDLC自动化 | 蓝绿金丝雀滚动与全量部署 | A | A | 正确 |  | 是 |  |  |  |
| 390 | 318 | 04_监控与日志 | CloudWatch Logs 与 Logs Insights | CDF | CDE | 错误 |  | 是 | 是 | 新增(104) | F 的“subscription filter 以 EventBridge 为目标”不存在；统计次数应使用 metric filter（E）。 |
| 391 | 177 | 03_弹性云方案 | Route 53 路由策略与区域切换 | A | A | 正确 | 是 | 是 |  |  |  |
| 392 | 149 | 01_SDLC自动化 | SAM 与 Lambda 别名渐进部署 | C | C | 正确 |  | 是 |  |  |  |
| 393 | 363 | 05_事件响应 | Config 规则自动修复 | A | A | 正确 |  | 是 |  |  |  |
| 394 | 249 | 05_事件响应 | EventBridge 事件驱动响应 | D | A | 错误 |  | 是 | 是 | 新增(104) | C 中“EventBridge 规则变更 CloudWatch alarm 状态”不存在该能力；D 的 CloudTrail data events 范围不包含 RDS 存储自动扩缩事件。 |
| 395 | 50 | 03_弹性云方案 | Route 53 路由策略与区域切换 | A | B | 错误 |  | 是 | 是 | 新增(104) | A 误以为每 Region 独立表即可满足全球可靠（无复制）；D 的“单区域 Lambda 在离用户最近的 Region 执行”与 Lambda 实际行为相反。 |
| 396 | 139 | 03_弹性云方案 | SQS 与 SNS 队列背压 | CD | CD | 正确 |  | 是 |  |  |  |
| 397 | 54 | 01_SDLC自动化 | 源码仓库与 CodeConnections 集成 | D | C | 错误 |  | 是 | 是 | 新增(104) | D、A 把 pullRequestStatusChanged 当作“PR 创建/有新代码”的触发器，与 CodeCommit 事件语义不符；CodeCommit 对应的是 pullRequestCreated / pullRequestSourceBranchUpdated。 |
| 398 | 21 | 01_SDLC自动化 | CodeBuild 构建与测试自动化 | D | D | 正确 |  | 是 |  |  |  |
| 399 | 389 | 02_配置管理与IaC | CloudFormation StackSets | D | A | 错误 |  | 是 | 是 | 新增(104) | C 误解 macro 可跨账户整体部署，并误称 Organizations 负责维护 StackSet 的目标列表（应为 StackSets 对 Organizations 的自动部署功能）；D 误以为 Control Tower landing zone 可直接引用 CDK construct 并自动应用其变更。 |
| 400 | 130 | 01_SDLC自动化 | CodeBuild 构建与测试自动化 | A | A | 正确 |  | 是 |  |  |  |
| 401 | 181 | 02_配置管理与IaC | Service Catalog 自助交付 | A | C | 错误 |  | 是 | 是 | 新增(104) | D 中 EventBridge 不具备漂移检测能力；A 中 CloudFormation drift detection 不是自动持续监控。 |
| 402 | 137 | 06_安全与合规 | WAF、Shield 与 Network Firewall | C | C | 正确 |  | 是 |  |  |  |
| 403 | 22 | 02_配置管理与IaC | CloudFormation 自定义资源、宏与模块 | B | B | 正确 |  | 是 |  |  |  |
| 404 | 366 | 01_SDLC自动化 | 源码仓库与 CodeConnections 集成 | ABD | ACE | 错误 |  | 是 | 是 | 新增(104) | B 的“CodePipeline source action 用于报告测试结果”不存在；F 把 CodeDeploy 的 appspec.yml 用于 CodeBuild 上传 S3；D 的 reports 段用途不是上传任意输出数据文件到 S3（应使用 artifacts 段）。 |
| 405 | 339 | 06_安全与合规 | 策略即代码与持续合规 | C | C | 正确 |  | 是 |  |  |  |
| 406 | 128 | 01_SDLC自动化 | CodeDeploy 部署与生命周期钩子 | BDE | BDE | 正确 |  | 是 |  |  |  |
| 407 | 48 | 02_配置管理与IaC | Organizations 与 Control Tower 账户工厂 | A | D | 错误 |  | 是 | 是 | 新增(104) | C 的“EventBridge 以 Service Catalog 为目标自动部署资源”不存在；B 的“StackSet 部署到组织管理账户”不成立；A 中 Service Catalog 不负责 SCP 部署。 |
| 408 | 92 | 05_事件响应 | EventBridge 事件驱动响应 | C | A | 错误 |  | 是 | 是 | 新增(104) | C 的“对 SNS topic 调用 SSM Run Command”不存在；B 的“Config 直接推评估结果到 SNS”与“SNS filter policy 按正文文本过滤”不符合实际。 |
| 409 | 93 | 03_弹性云方案 | 多可用区与多区域架构 | BD | BD | 正确 |  | 是 |  |  |  |
| 410 | 44 | 03_弹性云方案 | 数据库故障转移与切换演练 | B | D | 错误 |  | 是 | 是 | 新增(104) | A、B 的“CloudTrail 触发 Lambda/promote”不符合实际（CloudTrail 只记录日志）；C 的“CloudWatch alarm 直接调用 Lambda”不是 alarm 的直接动作；B 把 custom endpoint 误当自动切换端点。 |
| 411 | 395 | 01_SDLC自动化 | CodeArtifact 制品仓库 | C | C | 正确 |  | 是 |  |  |  |
| 412 | 278 | 06_安全与合规 | IAM 最小权限与角色设计 | B | D | 错误 |  | 是 | 是 | 新增(104) | A 的“把管理账户移入新 OU”与 Organizations 行为相反（管理账户不能放入 OU，且 SCP 从不限制管理账户）；B 误以为 SCP 能约束管理账户。 |
| 413 | 70 | 02_配置管理与IaC | Systems Manager Automation 与 State Manager | A | D | 错误 |  | 是 | 是 | 新增(104) | A 的“配置 SNS 直接调用 runbook”不存在；C 的“Lambda 作为 SNS event destination”概念错误（是 SNS 订阅 Lambda，不是 event destination）。 |
| 414 | 286 | 01_SDLC自动化 | CodeBuild 构建与测试自动化 | C | A | 错误 |  | 是 | 是 | 新增(104) | B 的“用 S3 跨构建主机缓存 Docker 层”不存在（CodeBuild 的 Docker layer cache 仅支持 local）；C 的“始终用最新镜像版本”不缓存层，无法提速。 |
| 415 | 231 | 06_安全与合规 | IAM Identity Center 与身份联合 | BE | BE | 正确 | 是 | 是 |  |  |  |
| 416 | 7 | 01_SDLC自动化 | CodeDeploy 与 Auto Scaling 组集成 | BD | AD | 错误 |  | 是 | 是 | 新增(104) | B 的“AppSpec file grants access to CodeDeploy”不存在；C 的“CodeDeploy 部署新建 AMI”不存在；E 的“以具体 EC2 实例列表为部署目标”不是 CodeDeploy 的支持方式。 |
| 417 | 439 | 01_SDLC自动化 | ECS 部署控制器与断路器 | A | A | 正确 |  | 是 |  |  |  |
| 418 | 362 | 03_弹性云方案 | CloudFront 源组故障转移 | B | A | 错误 |  | 是 | 是 | 新增(104) | B/C 的“在某个 Region 创建 CloudFront distribution”不存在（CloudFront 为全球服务）；“OpenSearch Multi-AZ with Standby 的 standby 放另一个 Region”不存在（standby 在同 Region 不同 AZ，跨 Region 用 cross-cluster replication）。 |
| 419 | 392 | 01_SDLC自动化 | Amazon ECR 容器镜像仓库 | C | C | 正确 |  | 是 |  |  |  |
| 420 | 109 | 05_事件响应 | EventBridge 事件驱动响应 | B | A | 错误 |  | 是 | 是 | 新增(104) | B 把周期性 Config 评估当作实时检测；本题要求最少停机，轮询类方案（B/C/D）都产生明显延迟窗口。 |
| 421 | 287 | 06_安全与合规 | IAM 最小权限与角色设计 | A | A | 正确 |  | 是 |  |  |  |
| 422 | 173 | 02_配置管理与IaC | Systems Manager Automation 与 State Manager | A | B | 错误 |  | 是 | 是 | 新增(104) | A 的 launch template 不存在 SSMAssociation 属性；C 的 runbook 名称不存在且 Association 不能以 ASG 为目标；D 的 SecretsManagerReadWrite 权限过宽。 |
| 423 | 5 | 03_弹性云方案 | Aurora 与 DynamoDB 数据层弹性 | A | A | 正确 | 是 | 是 |  |  |  |
| 424 | 119 | 03_弹性云方案 | 缓存与 CDN 加速 | D | D | 正确 |  | 是 |  |  |  |
| 425 | 449 | 02_配置管理与IaC | Organizations 与 Control Tower 账户工厂 | A | A | 正确 |  | 是 |  |  |  |
| 426 | 187 | 05_事件响应 | EventBridge 事件驱动响应 | D | D | 正确 |  | 是 |  |  |  |
| 427 | 467 | 01_SDLC自动化 | CodeBuild 构建与测试自动化 | B | B | 正确 | 是 | 是 |  |  |  |
| 428 | 334 | 02_配置管理与IaC | Organizations 与 Control Tower 账户工厂 | BDF | CDE | 错误 |  | 是 | 是 | 新增(104) | 无（均为真实服务/机制，差异在触发事件与跨账户代入方案是否正确）。 |
| 429 | 398 | 03_弹性云方案 | AWS Backup 跨区域跨账户备份 | B | A | 错误 |  | 是 | 是 | 新增(104) | C/D 的 AWS managed key 无法修改 key policy、不支持跨账户共享；B 的“用源账户 KMS key 加密中央 vault”依赖跨账户密钥共享（备份复制应使用目标账户自己的 CMK 重新加密），违背最安全要求。 |
| 430 | 110 | 01_SDLC自动化 | CodeArtifact 制品仓库 | BD | AD | 错误 |  | 是 | 是 | 新增(104) | C 的“用 AWS RAM 共享 CodeArtifact 仓库”不是支持的共享方式；B 忽视已有组织条件策略，改 Principal 不能解决根因（缺少 S3 连通性和角色权限）。 |
| 431 | 200 | 01_SDLC自动化 | SAM 与 Lambda 别名渐进部署 | B | B | 正确 |  | 是 |  |  |  |
| 432 | 196 | 02_配置管理与IaC | cfn-init 与 cfn-signal 实例引导 | CE | BE | 错误 |  | 是 | 是 | 新增(104) | C 中 AutoScalingScheduledAction update policy 不用于更新元数据；D 中 user data 不能对已运行实例重新执行。 |
| 433 | 164 | 05_事件响应 | Config 规则自动修复 | A | A | 正确 |  | 是 |  |  |  |
| 434 | 336 | 02_配置管理与IaC | CloudFormation StackSets | C | A | 错误 |  | 是 | 是 | 新增(104) | C/D 的“self-managed permissions + 以 root OU 为部署目标”不成立——OU 目标仅支持 service-managed 权限。 |
| 435 | 71 | 05_事件响应 | EventBridge 事件驱动响应 | BCE | ACE | 错误 |  | 是 | 是 | 新增(104) | B 的 GetLoginProfile 不会在新建用户时发生；F 的“把邮箱订阅到 SQS 队列”不存在。 |
| 436 | 476 | 03_弹性云方案 | Application Auto Scaling 与 Lambda 并发 | D | D | 正确 |  | 是 |  |  |  |
| 437 | 321 | 02_配置管理与IaC | CloudFormation Hooks 与主动控制 | A | A | 正确 |  | 是 |  |  |  |
| 438 | 264 | 01_SDLC自动化 | CodeArtifact 制品仓库 | AE | CD | 错误 |  | 是 | 是 | 新增(104) | A 把 unlisted 当成“不可下载”，与 CodeArtifact 实际行为相反（unlisted 仍可按版本号下载）；E 的 origin control 配置方向与要求相反。 |
| 439 | 369 | 02_配置管理与IaC | 变更集与嵌套栈 | A | B | 错误 |  | 是 | 是 | 新增(104) | D 编造了“模板可配置 CloudFormation 把日志发到 CloudWatch”的功能；A 的 detect root cause capability 不是 CloudFormation 的标准 API 能力；C 的 runbook 用途错误（Custom Resource，不是 nested stack），且 SSM 不需要激活。 |
| 440 | 41 | 05_事件响应 | 告警到工单与聊天自动化 | D | C | 错误 |  | 是 | 是 | 新增(104) | A 把 EventBridge 事件当成 CloudWatch Logs 日志，且 subscription filter 不能直接订阅 SNS；B 把 CodePipeline 状态变化当作 CloudTrail 事件；D 的方式不满足“审批请求/状态变化自动通知”。 |
| 441 | 294 | 03_弹性云方案 | EC2 Auto Scaling | C | C | 正确 |  | 是 |  |  |  |
| 442 | 208 | 04_监控与日志 | 容器可观测性与托管 Prometheus | BCE | BCD | 错误 |  | 是 | 是 | 新增(104) | E 与 AMP 实际行为相反（AMP alert manager 通过 SNS 主题策略向 aps.amazonaws.com 授权，不使用客户 IAM role）；A 把 remote write 当作告警通道。 |
| 443 | 370 | 03_弹性云方案 | Route 53 路由策略与区域切换 | C | A | 错误 |  | 是 | 是 | 新增(104) | 无明显不存在的服务/API；C/D 错在 ALB 是负载均衡器（与该服务约束冲突）且非最小改动，另外 simple routing 记录不能附健康检查，必须先改加权。 |
| 444 | 346 | 04_监控与日志 | CloudWatch 告警与复合告警 | AD | AD | 正确 |  | 是 |  |  |  |
| 445 | 301 | 05_事件响应 | Run Command 与 Session Manager | B | A | 错误 |  | 是 | 是 | 新增(104) | C 把 patch baseline 当作能安装 SSM Agent（Patch Manager 只装补丁）；B 针对的是“Agent 缺失”，与题干 Agent 已装不符。 |
| 446 | 216 | 03_弹性云方案 | 无服务器弹性与异步调用 | B | D | 错误 |  | 是 | 是 | 新增(104) | A 中“把现有标准队列改为 FIFO 队列”不成立（SQS 不支持原地转换队列类型，需新建队列）；C 的 S3 Transfer Acceleration 与该问题无关。 |
| 447 | 373 | 05_事件响应 | EventBridge 事件驱动响应 | D | D | 正确 |  | 是 |  |  |  |
| 448 | 178 | 06_安全与合规 | 策略即代码与持续合规 | C | C | 正确 |  | 是 |  |  |  |
| 449 | 304 | 03_弹性云方案 | 负载均衡跨区与后端故障恢复 | A | A | 正确 | 是 | 是 |  |  |  |
| 450 | 368 | 01_SDLC自动化 | 源码仓库与 CodeConnections 集成 | ACF | ADE | 错误 |  | 是 | 是 | 新增(104) | B 把 SCP 的 Allow 当作“允许列表”（SCP 只是权限上限，不能授权也不能限制已 Allow * 的权限）；C 误认为连接可跨 Region 复用（连接是 Regional 资源）；F 中 “CodePipefine” 为拼写错误，且 CodePipeline 流水线不是 CloudFormation Git sync 方案。 |
| 451 | 175 | 02_配置管理与IaC | Golden AMI 与 EC2 Image Builder | D | D | 正确 |  | 是 |  |  |  |
| 452 | 224 | 05_事件响应 | ECS 与 EKS 故障排查 | B | A | 错误 |  | 是 | 是 | 新增(104) | B 的 ContainerInstanceCount 指标不能记录 stopped task；D 中 EC2_INSTANCE_TERMINATING lifecycle hook 与 ECS 任务停止无关，“SystemEventLog”并非 ECS 停止任务日志文件。 |
| 453 | 135 | 01_SDLC自动化 | 源码仓库与 CodeConnections 集成 | A | A | 正确 |  | 是 |  |  |  |
| 454 | 86 | 06_安全与合规 | 安全组与网络 ACL 设计 | B | B | 正确 | 是 | 是 |  |  |  |
| 455 | 242 | 02_配置管理与IaC | Systems Manager Automation 与 State Manager | C | C | 正确 | 是 | 是 |  |  |  |
| 456 | 11 | 06_安全与合规 | IAM Identity Center 与身份联合 | ADE | BCF | 错误 |  | 是 | 是 | 新增(104) | D 的“assign to OUs and IAM policies”不存在（OU 是 Organizations 概念，Permission Set 绑定 account）；E 的“在 Identity Center 给用户打标签并映射”不是受支持做法。 |
| 457 | 40 | 03_弹性云方案 | 多可用区与多区域架构 | BE | BD | 错误 |  | 是 | 是 | 新增(104) | E 的跨 AZ NAT gateway 不存在；A 把 NAT instance 放进 ASG 不可行；C 的单实例 recover 不满足多 AZ 高可用。 |
| 458 | 129 | 01_SDLC自动化 | CodeBuild 构建与测试自动化 | ABC | BCE | 错误 |  | 是 | 是 | 新增(104) | A 的“临时容器会被其他 CodeBuild 用户看到”不成立；F 把混淆当加密不符合安全实践；D 在 S3 中存明文变量不安全。 |
| 459 | 215 | 06_安全与合规 | IAM 最小权限与角色设计 | C | C | 正确 |  | 是 |  |  |  |
| 460 | 107 | 03_弹性云方案 | 数据库故障转移与切换演练 | D | D | 正确 |  | 是 |  |  |  |
| 461 | 269 | 05_事件响应 | 安全事件响应 | C | B | 错误 |  | 是 | 是 | 新增(104) | 无（各错误项都是真实服务，问题在于缺少 Detective 式摘要视图/网络流量分析或开销过大）。 |
| 462 | 381 | 01_SDLC自动化 | 流水线自动化测试分层 | AC | BD | 错误 |  | 是 | 是 | 新增(104) | A 的“configure the deployment stage for automatic rollback”不是 CodePipeline 的原生配置（自动回滚需由 CodeDeploy 部署组等实现）；C 把 Inspector 当作构建期源码扫描器；E 检查时机错误。 |
| 463 | 377 | 03_弹性云方案 | 多可用区与多区域架构 | B | B | 正确 |  | 是 |  |  |  |
| 464 | 1 | 04_监控与日志 | CloudWatch Logs 与 Logs Insights | B | A | 错误 |  | 是 | 是 | 新增(104) | B 的“用 Logs Insights query 自动 populate CloudWatch metrics”不是原生功能；C 的“Lambda 响应元数据写入 ALB access logs”不存在；D 的 X-Ray insights 不会生成带自定义维度的 CloudWatch 指标。 |
| 465 | 344 | 02_配置管理与IaC | Systems Manager Automation 与 State Manager | C | A | 错误 |  | 是 | 是 | 新增(104) | 无（均为真实服务；错误项的问题是开发量更大/需额外封装，而非不存在）。 |
| 466 | 303 | 02_配置管理与IaC | Organizations 与 Control Tower 账户工厂 | AC | DE | 错误 |  | 是 | 是 | 新增(104) | A/B 的“Create an EventBridge event”不存在——EventBridge 不能用来创建托管账户；C 手动创建 AWSControlTowerExecution 角色不等于注册账户。 |
| 467 | 409 | 01_SDLC自动化 | 源码仓库与 CodeConnections 集成 | D | A | 错误 |  | 是 | 是 | 新增(104) | 无明显不存在的服务/API（CodeConnections source action、CodePipeline manual approval、CloudFormation Git sync 都是真实功能）；D 的问题是引入持续的部署内人工审批且未使用 Git sync/PR 评审，不是最低开销。 |
| 468 | 42 | 06_安全与合规 | 策略即代码与持续合规 | C | C | 正确 |  | 是 |  |  |  |
| 469 | 113 | 05_事件响应 | Run Command 与 Session Manager | A | C | 错误 |  | 是 | 是 | 新增(104) | A 的“EventBridge 监听 EC2 登录事件”不存在；D 的“AWS Config 附加 SCP”与“SCP 用于允许连接 SSM”均不存在且与 SCP 行为相反；B 与无互联网前提冲突。 |
| 470 | 456 | 03_弹性云方案 | 无服务器弹性与异步调用 | B | B | 正确 | 是 | 是 |  |  |  |
| 471 | 435 | 04_监控与日志 | CloudWatch 代理与自定义指标 | A | A | 正确 |  | 是 |  |  |  |
| 472 | 290 | 03_弹性云方案 | ECS 与 EKS 容器弹性 | D | D | 正确 | 是 | 是 |  |  |  |
| 473 | 313 | 05_事件响应 | EventBridge 事件驱动响应 | ADE | BDE | 错误 |  | 是 | 是 | 新增(104) | F 把调用权限归到被调用的状态机自身（实际是 EventBridge 规则目标角色的权限，E 已覆盖）；A 把 schema discovery 当作 pattern 匹配调试工具，不符合其用途。 |
| 474 | 351 | 06_安全与合规 | IAM 最小权限与角色设计 | AC | CE | 错误 |  | 是 | 是 | 新增(104) | B 的“用 SCP 授予权限”与 SCP 实际行为相反（SCP 从不授予权限）；A 的“把 CreateAndManageUsers 角色附加给开发者”概念错误。 |
| 475 | 171 | 01_SDLC自动化 | CodeBuild 构建与测试自动化 | D | B | 错误 |  | 是 | 是 | 新增(104) | D 中“在 buildspec 将 report group 配置为 artifact”不存在（report group 与 artifacts 是不同的输出类型）；C 中“report expiration time”配置项不存在。 |
| 476 | 229 | 06_安全与合规 | IAM 最小权限与角色设计 | A | D | 错误 |  | 是 | 是 | 新增(104) | B 与 PowerUserAccess 实际权限相反（其不授予 IAM 操作）；C 的 Deny iam:* 会阻断 SLR 创建；A 的管理账户 IAM 用户不是推荐做法。 |
| 477 | 64 | 01_SDLC自动化 | CodePipeline 流水线编排 | D | D | 正确 |  | 是 |  |  |  |
