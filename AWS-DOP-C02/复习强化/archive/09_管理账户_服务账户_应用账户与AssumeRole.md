# 管理账户、服务账户、应用账户与 AssumeRole（读懂版）

> 这版先讲“为什么要分账户、谁信任谁”的故事，再给 trust policy、CLI 和常见题型。看完应能回答：**谁是管理账户？谁是共享服务账户？谁是应用账户？跨账户部署时该在哪边配置信任？**

## 0. 先看一个公司场景

一家公司有 300 个 AWS 账户，大致分成三类：

1. **管理账户（Management Account）**：公司组织（AWS Organizations）的管理入口，负责建账户、分 OU、SCP 根策略、账单、注册安全服务的委派管理员。它权限最大，**不跑业务**；SCP 也**不限制管理账户**，避免管理员把自己锁死。
2. **服务账户（共享服务/工具账户，Shared Services / Tooling Account）**：放 CI/CD（CodePipeline、CodeBuild）、制品（S3 artifact bucket、ECR、CodeArtifact）、共享网络/日志工具。它自己不运行业务；部署时去“借用”应用账户的角色。
3. **应用账户（Application / Workload Account）**：真正跑业务的账户，按 dev/test/prod 或团队放在不同 OU 里；里面创建部署角色和业务资源。

另外经常还会拆出 **日志归档账户（Log Archive）**、**安全审计账户（Security Tooling，常做 GuardDuty/Security Hub/Config 委派管理员）**、**网络账户**。它们不是 DOP 题里每道都出现，但理解“账户隔离”很关键。

**为什么要分账户？** AWS 账户是强隔离边界（配额、账单、权限爆炸半径、审计）。生产一个账号、测试一个账号、工具一个账号，出事故不会一锅端；但跨账户就需要 **AssumeRole**。

### 0.1 Control Tower 与这三类账户的关系
- Control Tower 的管理账户就是 Organizations 管理账户；**不要放业务负载**。
- 启用 Control Tower 时建立 **Log Archive** 和 **Audit/Security** 账户：一个集中收 CloudTrail/Config 日志，另一个常作为 GuardDuty/Security Hub 的委派管理员；业务在 Workload OU 的 Application 账户里。
- Control Tower 会在成员账户创建基线角色（如 `AWSControlTowerExecution`，信任 Control Tower 管理账户）用于纳管和基线；日常部署不要依赖它，仍应使用自建部署角色 + 流水线 AssumeRole。
- 反例：应用账户角色 trust 应该信任集中 DevOps 账户的调用角色（不是让中央角色信任应用账户）；Q125 的 EKS 跨账户部署同理，同时还要把角色 ARN 配到应用账户 EKS 权限。

---

## 1. 先纠正一个术语：service account 有三种含义

考试里 “service account” 不是 Organizations 的正式账户类型，要按上下文区分：

1. **账户级的共享服务/工具账户**：上面说的 Service/Shared Services account。它的角色通过 `sts:AssumeRole` 去应用账户部署（Q29、Q125、Q121）。
2. **IAM 服务角色（service role / service-linked role）**：不是账户，是给 AWS 服务用的 IAM Role，例如 CodeBuild service role、Lambda execution role、CloudFormation service role；名称 `AWSServiceRoleFor...` 的是服务关联角色。信任主体通常是 `codebuild.amazonaws.com`、`lambda.amazonaws.com` 这类服务。
3. **Kubernetes ServiceAccount**：Pod 在 K8s 集群里的身份，不是 AWS 账户；通过 **IRSA**（OIDC）或 **EKS Pod Identity** 映射到 IAM Role，获得临时 AWS 凭证。Pod Identity 需 EKS Pod Identity Agent + EKS Auth API；IRSA 需 OIDC provider + trust policy 的 `:sub` 条件（`system:serviceaccount:<namespace>:<sa>`）。

---

## 2. AssumeRole 到底谁要配什么？

假设：

- 服务账户 `111111111111`，流水线角色 `CodePipelineServiceRole`；
- 应用账户 `222222222222`，部署角色 `AppDeployRole`。

流水线要部署到应用账户，必须同时满足 3 个条件：

1. **应用账户的 AppDeployRole 信任服务账户的 CodePipelineServiceRole**（trust policy 写在**被代入的角色**所在账户）；
2. **服务账户的调用方有 `sts:AssumeRole` 权限**（identity policy 允许 assume 目标 role ARN）；
3. **AppDeployRole 自己的 identity policy 允许部署动作**（CloudFormation/ECS/EKS/S3 读等）。

### Trust policy 示例（放在应用账户的 AppDeployRole 上）

```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Effect": "Allow",
    "Principal": {
      "AWS": "arn:aws:iam::111111111111:role/CodePipelineServiceRole"
    },
    "Action": "sts:AssumeRole",
    "Condition": {
      "StringEquals": { "aws:PrincipalOrgID": "o-xxxxxxxxxx" }
    }
  }]
}
```

> 注意：trust policy 只回答“谁能扮演我”，**不决定扮演后能做什么**；能做什么看 AppDeployRole 的权限策略。

### 调用方权限示例（放在服务账户的流水线角色上）

```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Effect": "Allow",
    "Action": "sts:AssumeRole",
    "Resource": "arn:aws:iam::222222222222:role/AppDeployRole"
  }]
}
```

### CLI 手动验证

```bash
aws sts assume-role \
  --role-arn arn:aws:iam::222222222222:role/AppDeployRole \
  --role-session-name deploy-test
```

成功后会返回 `AccessKeyId / SecretAccessKey / SessionToken` 临时凭证；CloudTrail 中身份显示为 `arn:aws:sts::222222222222:assumed-role/AppDeployRole/deploy-test`。也可以写进 `~/.aws/config` 的 `role_arn` + `source_profile` 切换 profile。

---

## 3. 四种常见跨账户场景（按故事理解）

### 场景 A：集中 DevOps 账户的 CodePipeline 部署到应用账户
- 应用账户建部署角色，trust 信任集中流水线角色；
- 流水线动作指定目标角色 `RoleArn`；
- 还要检查：制品桶 policy 允许目标角色读；KMS key policy 允许目标角色 `kms:Decrypt`（**必须 customer managed KMS key**，AWS managed key 的 key policy 不能改、不能跨账户共享，Q121）；
- 如果部署到 EKS，还要在应用账户把部署角色 ARN 配到 EKS access entry/aws-auth（Q125）。

### 场景 B：Lambda 搬到专用账户后仍要创建 Organizations 新账户
Organizations 的 `CreateAccount` 权限在**管理账户**。所以：
1. 在管理账户建一个有 `organizations:CreateAccount` 的角色；
2. 让它信任专用账户的 Lambda execution role；
3. Lambda 代码里执行 `sts:AssumeRole` 扮演管理账户这个角色（Q247）。

不是在专用账户开个 delegated administration 就能创建账户；方向是“新账户的 Lambda → 管理账户受信角色”。

### 场景 C：开发者没有资源权限，但要用 CloudFormation 部署
- 建一个 **CloudFormation service role**，信任 `cloudformation.amazonaws.com`，权限只给模板需要的资源动作；
- 开发者角色有 `cloudformation:CreateStack/UpdateStack` + **`iam:PassRole`** 把 service role ARN 传给 CloudFormation；
- 不是给开发者 `AdministratorAccess`，也不是直接 `cloudformation:*`（Q61）。

`iam:PassRole` 和 `sts:AssumeRole` 不同：前者是“允许把角色交给 AWS 服务用”，后者是“我自己借用角色身份”。

### 场景 D：第三方监控 SaaS 读取你的账户指标
- 创建一个只读角色，trust policy principal 是第三方 AWS 账户/角色，并加 **ExternalId** 条件防止 confused deputy；
- 第三方用自己的身份 `sts:AssumeRole` 进来；权限策略只给需要的读权限。

---

## 4. 相关概念：SCP / 权限边界 / 资源策略 / 信任策略（用一句话区分）

- **信任策略**：写在被代入角色上，**谁能 AssumeRole 我**（不决定 assume 后做什么）。
- **身份策略**：给用户/角色，**它能做什么**。
- **资源策略**：挂在资源上（S3 桶、KMS key、Lambda、ECR repo、API Gateway），**谁能访问这个资源**；很多跨账户资源（S3/KMS）需要资源策略 + 身份侧允许配合。
- **权限边界**：挂在单个 IAM 用户/角色上，**限制该实体身份策略的最大权限**，不授予权限；它**不能阻止别人修改该角色**（Q26 的坑）。
- **SCP**：挂在 Organizations root/OU/账户，只限制成员账户 IAM 主体，不授予权限；**管理账户不受限**；不能挂 IAM 用户/组/角色。

完整对比见 `12_IAM策略_权限边界_资源策略_信任策略速查.md`。

---

## 5. 跨账户流水线/部署的检查清单（考试排错顺序）

1. **调用方 identity policy** 有没有 `sts:AssumeRole`？
2. **目标角色 trust policy** 是否信任调用方 principal（注意方向：trust 在目标账户）？
3. **目标角色权限策略** 是否允许部署动作（CloudFormation/ECS/EKS 等）？
4. **制品桶 policy** 是否允许目标角色 `s3:GetObject`？
5. **KMS key policy** 是否允许目标角色 `kms:Decrypt`（且必须是 customer managed key）？
6. **SCP / 权限边界** 是否拦截？
7. **EKS/ECS 等资源端** 是否把角色 ARN 加入 access entry/aws-auth/任务权限？
8. **Q464 特例**：pipeline 在 Account A，artifact 由 B 产出、C 消费——artifact 不能直接从 B 给 C，必须在 pipeline account A 增加中间动作消费并重新发布。

---

## 6. 高频易错点（对应错题）

| 错误想法 | 正确逻辑 | 错题 |
|---|---|---|
| trust policy 写在调用方账户 | trust 写在被代入角色账户；调用方要有 `sts:AssumeRole` | Q29、Q125 |
| 应用账户角色信任集中 DevOps 账户，却说成反向 | 应用账户角色信任 DevOps 账户的调用角色 | Q125 |
| Lambda 在专用账户就能创建 Organizations 账户 | 在管理账户建受信角色，Lambda 去 AssumeRole | Q247 |
| 给被保护角色加权限边界，阻止别人改它 | 权限边界只限制该角色自己的权限，不阻止别人改；保护角色用 SCP Deny | Q26 |
| CloudFormation 要给开发者全部资源权限 | service role 持资源权限，开发者只需 `iam:PassRole` | Q61 |
| 跨账户 CFN 用默认 `aws/s3` KMS key 即可 | 托管 key 的 key policy 不能改，要用 CMK + key policy 授权目标角色 | Q121 |
| 跨账户 artifact 直接 B→C | 要先经 pipeline account A 重新发布 | Q464 |
| 只检查角色权限，忘了资源策略 | S3/KMS/ECR 等还看资源策略/key policy | Q121、Q239 |
| K8s ServiceAccount 当 AWS 账户 | 它是 K8s 身份，通过 IRSA/Pod Identity 获得 IAM 角色凭证 | Q319、Q298 |

---

## 7. 一张纸速记

1. **管理账户**：建组织/OU/SCP/账单/委派管理员；不受 SCP 限制；不放业务。
2. **服务账户**：放 CI/CD/制品/共享网络；通过 `sts:AssumeRole` 去应用账户部署。
3. **应用账户**：跑业务；部署角色 trust 信任服务账户调用角色。
4. **AssumeRole 三方条件**：调用方 `sts:AssumeRole` + 目标 trust policy 信任 + 目标角色权限。
5. **跨账户流水线四件套**：目标角色 trust/权限 + 制品桶 policy + CMK key policy。
6. **CFN service role** + `iam:PassRole`：服务角色持有资源权限，调用者只负责传角色。
7. **Organizations CreateAccount**：管理账户的受信角色。
8. **SCP/权限边界**：只限权不授权；SCP 是组织级，权限边界是单个实体上限；都不解决“角色信任”。
9. **Kubernetes ServiceAccount**：IRSA 需 OIDC provider + `:sub` 条件；Pod Identity 需 EKS Auth API + Agent add-on。

---

## 8. AWS 官方文档

- [Organizations 管理账户最佳实践](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_best-practices_mgmt-acct.html)
- [访问成员账户 / OrganizationAccountAccessRole](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_accounts_access.html)
- [IAM 跨账户角色](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_common-scenarios_aws-accounts.html)
- [IAM roles 概念](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_terms-and-concepts.html)
- [iam:PassRole](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_passrole.html)
- [CodePipeline 跨账户](https://docs.aws.amazon.com/codepipeline/latest/userguide/pipelines-create-cross-account.html)
- [CloudFormation service role](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-iam-servicerole.html)
- [EKS access entries](https://docs.aws.amazon.com/eks/latest/userguide/access-entries.html)

*配套：`12_IAM策略_权限边界_资源策略_信任策略速查.md`、`10_AWS服务关联关系与常见配置图谱.md`、`06_错题选项逐项解析.md`。*
