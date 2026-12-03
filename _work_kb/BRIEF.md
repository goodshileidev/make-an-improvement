# 备考知识库内容编写规范（CISSP / CISA / 软考架构师）

目标：为每门认证产出一份与 `MLA-C01` 同构的「五层知识体系与备考知识库」。
你只负责**内容 JSON**，Excel 由 `build_kb.py` 统一生成。不要自己写 Excel。

## 一、结构（五层）

考试领域 → 知识模块 → 知识点/技术 → 子功能/组件（L4） → 技术原理与考试场景（L5）

每个领域一张工作表，16 列，字段固定如下（顺序不可变）：

| 列 | 字段 | 说明 |
|---|---|---|
| A | 考试领域 | 例如 `Domain 1：安全与风险管理` |
| B | 领域权重 | 官方权重（如 `16%`）；无官方权重时写 `—` |
| C | 知识模块 | 领域下的模块，例如 `安全治理与策略` |
| D | 知识点/技术 | 具体概念、技术、流程；**一行一主题** |
| E | 英文名称 | 官方英文名或通用英文术语；中文独有内容可留空字符串 |
| F | L4 子功能/组件 | 该主题包含的关键要素，顿号分隔 |
| G | 功能说明 | 它是什么、解决什么问题（60–110 字） |
| H | L5 技术原理/关键知识 | 原理、机制、流程、公式、判断逻辑（80–140 字） |
| I | 关键配置/术语 | 考试会出现的具体术语、参数、标准条款、算法名 |
| J | 典型业务场景 | 什么场景下会用到（40–80 字） |
| K | 考试判断点 | 这门考试会怎么考、看到什么关键词该选它（50–100 字） |
| L | 易混淆概念/区别 | 与相邻概念的差别，一句话点破 |
| M | 学习优先级 | `高` / `中` / `低` |
| N | 范围/版本备注 | 版本、标准年份、易过期内容；没有就空字符串 |
| O | 学习状态 | 固定 `未开始`（生成器填） |
| P | 个人笔记 | 空字符串（生成器填） |

## 二、内容质量要求

1. **准确**：以官方考纲（CISSP 2024-04-15 版、CISA 2024-08-01 版、软考系统架构设计师 2022 版大纲）为准。标准编号（ISO/IEC 27001、NIST SP 800-53、COBIT 2019、ITAF 等）必须写对；不确定就不写具体条款号。
2. **面向考试**：K 列（考试判断点）必须能指导做题——典型题干线索、正确选项特征、常见干扰项。不要写“很重要”这类空话。
3. **不重复**：同一概念只出现一次；跨领域撞车时归到最贴切的领域。
4. **不编造**：不编造统计数据、通过率、链接、标准条款号、产品功能。不确定的细节用概括表述。
5. **语言**：中文为主，专有名词保留英文（如 `Bell-LaPadula`、`TOGAF`、`Saga`）。不要中英混排时加多余空格。
6. **深度对齐 MLA-C01**：G/H 两列是主体，不能只有一句话；I 列要具体到术语/参数级。
7. **每张领域表 8–12 行**，每行主题不重复；模块名 2–6 个字/词，同模块行相邻。
   AWS 三门（SAP-C03 / SCS-C03 / DOP-C02）已按 MLA-C01 广度扩充为每领域 16–18 行；各认证的确切行数以 `validate_kb.py` 的 `EXPECT` 为准。
   重建 AWS 三门：`_work_kb/rebuild_aws.sh <spec.json> <输出目录> <标题>`（校验 → 主工作簿 → 拆分 → 校验拆分 → README → 缩放 200%）。

## 三、JSON Schema（严格按此输出）

```json
{
  "cert": "CISSP",
  "title": "CISSP 知识体系与备考知识库",
  "subtitle": "五层结构：考试领域 → 知识模块 → 安全概念/技术 → 子功能/组件 → 原理与考试场景",
  "weight_note": "领域权重依据 ISC2 2024-04-15 起生效的考试大纲。",
  "domains": [
    {"name": "Domain 1：安全与风险管理", "weight": "16%",
     "goal": "建立治理、风险、合规与业务连续性的整体视角",
     "content": "安全治理、风险管理、BCP/DRP、法律法规、职业道德、威胁建模"}
  ],
  "knowledge_sheets": [
    {"sheet": "01_安全与风险管理", "domain": "Domain 1：安全与风险管理",
     "rows": [
       {"module": "安全治理与策略", "concept": "安全治理", "en": "Security Governance",
        "l4": "治理与管理的区别、董事会职责、治理框架、策略层级",
        "desc": "……",
        "l5": "……",
        "terms": "……",
        "scenario": "……",
        "exam_tip": "……",
        "confusion": "……",
        "priority": "高",
        "note": ""}
     ]}
  ],
  "comparisons": {"sheet": "09_概念对比", "rows": [
    {"topic": "BCP vs DRP", "diff": "……", "judge": "……"}]},
  "basics": {"sheet": "10_基础概念", "rows": [
    {"module": "风险管理", "concept": "SLE", "definition": "……",
     "formula": "SLE = 资产价值 × 暴露因子", "exam": "……"}]},
  "focus": {"sheet": "11_考试重点", "rows": [
    {"domain": "Domain 1：安全与风险管理", "topic": "风险处置四选项",
     "know": "……", "priority": "高", "trap": "……"}]},
  "resources": {"sheet": "12_范围与资料", "rows": [
    {"category": "官方考纲", "name": "……", "url": "……", "use": "……"}]}
}
```

字段约束：
- `knowledge_sheets` 的顺序 = 领域顺序；`sheet` 名用 `NN_领域简称`，NN 从 01 递增。
- `comparisons.rows` 每行 3 字段：topic / diff / judge，12–15 行。
- `basics.rows` 15–18 行，`formula` 可以是公式、判定规则或“关联：A、B”。
- `focus.rows` 20–24 行，覆盖全部领域。
- `resources.rows` 6–8 行，**只能用任务描述中给出的白名单链接**，不得自造 URL。
- 所有字符串非空（note 可为空字符串）；不要用 markdown 标记。

## 四、示例行（深度参照）

```json
{"module": "风险管理", "concept": "风险处置策略", "en": "Risk Treatment Options",
 "l4": "规避、转移、缓解、接受；剩余风险；风险容忍度",
 "desc": "识别风险后选择处置方式：规避是停止产生风险的活动，转移是通过保险或合同把财务后果转给第三方，缓解是加控制降低可能性或影响，接受是在容忍度内保留并持续监控。四种策略可以组合使用。",
 "l5": "处置决策依据风险值与风险容忍度：风险值 = 可能性 × 影响。转移不消除风险，只转移财务后果，组织仍对声誉与合规负责；接受必须由业务所有者书面确认并纳入监控，不能默认忽略。处置后剩余风险需重新评估，直到落入容忍度。",
 "terms": "Risk Avoidance、Risk Transfer、Risk Mitigation、Risk Acceptance、Residual Risk、Risk Tolerance、Risk Appetite",
 "scenario": "业务部门要求上线一个高风险的第三方支付集成，需要在保险、额外控制与放弃功能之间做取舍。",
 "exam_tip": "题干出现保险、外包、合同条款→转移；出现“停止业务/不上线”→规避；出现“加控制/加密/审批”→缓解；出现“书面接受并记录”→接受。注意：转移后责任仍在原组织。",
 "confusion": "规避是改变活动本身；缓解不改变活动，只降低风险；接受不是不作为，而是有记录的决策。",
 "priority": "高", "note": ""}
```

## 五、交付

把 JSON 写到任务指定路径，必须通过：

```bash
python3 -I -c "import json;d=json.load(open('<路径>'));print(len(d['knowledge_sheets']), sum(len(s['rows']) for s in d['knowledge_sheets']), len(d['comparisons']['rows']), len(d['basics']['rows']), len(d['focus']['rows']), len(d['resources']['rows']))"
```

最后用 3–6 行汇报：各表行数、你认为最薄弱的 2–3 处、是否有拿不准的事实。

## 六、题库导入流程（AWS SAP-C03 / DOP-C02，2026-12 建立）

环境：
- Excel 生成用项目根目录的 `.venv`（`python3 -m venv .venv && .venv/bin/pip install openpyxl`）。
- 解析 PDF 需要 PyMuPDF：本机 Python 3.15 没有现成 wheel（会从源码编译 MuPDF，极慢），用系统自带 3.9 建环境：
  `/usr/bin/python3 -m venv ~/.venv-pdf && ~/.venv-pdf/bin/pip install --only-binary=:all: pymupdf`，
  解析脚本一律 `~/.venv-pdf/bin/python -I <脚本> <pdf路径> …`（PDF 是外来文件，用 -I 隔离运行）。

步骤（以 SAP 为例，中间文件都在 `AWS-SAP-C03/_work/`）：
1. 解析：`parse_qbank.py <pdf> <dop_en|dop_cn|sap_en|sap_cn> <questions_xx.json>`；ExamTopics 版（Topic/Question #N、中英交替）用 `parse_qbank_examtopics.py`。
   - 每次解析后核对：题号无缺漏、答案字母都在选项里、中英同号题答案一致。
   - 已知坑：SAP 中文版题号有「问题编号：N」「问题号:N」和未翻译的「Question No : N」（可能紧贴上一行末尾）三种写法；
     ExamTopics 版连字编码 ¬=fi ®=ffi ¯=ffl \xad=fl，投票条标签会漏到下一题（`clean_votes` 处理）。
2. 匹配：`qbank_prep.py` 生成批次与候选知识点 → 子代理逐题匹配写 `map_<起>_<止>.json` → `qbank_check_map.py` 校验。
   补充题库（如 SAP-C02）先按题干相似度（≥0.65）与主题库去重（`c02_overlap.json`），只匹配新增题（`map_c02_unique.json`）。
3. 重建：`rebuild_aws.sh <spec.json> <证书目录> <标题> <work目录> <来源说明>`，再跑 `verify_qbank_outputs.py <证书目录>`。
4. take-exam（xexam）导入文件：`make_xexam_bank.py <spec> <work> <输出.xlsx> [--exclude N] [--c02]`，
   六列格式（A–C 英/中/日题目，D–F 英/中/日答案）；表头行 C 列带假名、E 列带【答案】，xexam 才会识别为六列格式。
   本地演练：编译 `take-an-exam/backend`（cargo build），`xexam-backend import <文件> --data <临时目录>`，确认 0 unreadable。
5. SAP-C02（ExamTopics）答案规则：PDF 的 Correct Answer 常与社区投票不符，以 `qbank_answer.pick_answer` 为准
   （投票第一且个数符合「选几项」→ 投票；否则 PDF 答案）。
6. 不经网页、直接写入线上 take-exam 的 SQLite（2026-12-03 用此法导入了 SAP-C03 597 题、SAP-C02 补充 92 题，即题库 4、5）。
   线上库在 ai-dev-server（`ssh ai-dev-server`）的容器 `xexam-backend`，数据卷 `xexam_backend_data:/data/xexam.db`（WAL）。
   159 根分区已满，文件只经容器 `/tmp`（tmpfs）中转；服务端不缓存题库，写完刷新页面即可，不用重启。脚本在 `_work_kb/xexam_live/`：
   1. 备份：`backup_db.sh` 取一致副本到本机（含 admin 密码哈希，不要外传）。
   2. 导入：`ssh ai-dev-server "docker exec -i xexam-backend sh -c 'mkdir -p /tmp/imp && cat > \"/tmp/imp/<文件名>.xlsx\" && xexam-backend import \"/tmp/imp/<文件名>.xlsx\" --data /data; rm -rf /tmp/imp'" < <文件名>.xlsx`
      （题库名取自文件名；中文文件名可先 base64 再在容器里解码，避免引号问题。）
   3. **坑**：命令行导入建的是旧式题库（`legacy_ids=1`，题号不带题库前缀），再导第二个文件会更新并停用这个题库的题目。
      所以每导完一个就转换：`query_banks.sh` 取题号 → `legacy_to_scoped.py <json> <题库id> <题数> <run.sh>` →
      `ssh ai-dev-server 'docker run --rm -i --tmpfs /tmp:rw,mode=1777 -v xexam_backend_data:/data alpine:3.21 sh -s' < run.sh`。
      转换后与网页「新建题库」导入完全一致，以后可在网页上「更新已有题库」。
   4. 核对：题库表 legacy_ids=0、题数对；旧题库、考试记录、用户与备份相比无变化；`docker logs --since 15m xexam-backend` 无错误。
