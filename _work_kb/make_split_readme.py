import sys, os, openpyxl

SRC, OUTDIR, TITLE = sys.argv[1], sys.argv[2], sys.argv[3]
wb = openpyxl.load_workbook(SRC)

def dwidth(s):
    return sum(2 if ord(ch) > 0x2E80 else 1 for ch in s)

def pad(s, w):
    return s + " " * max(0, w - dwidth(s))
lines = [f"{TITLE} · 知识库拆分说明", "=" * 46, ""]

lines += ["一、拆分规则", "-" * 12]
lines.append(f"1. 主工作簿 `{os.path.basename(SRC)}` 的每个工作表，分别保存为同名的独立 .xlsx 文件"
             f"（本目录共 {len(wb.sheetnames)} 个文件）。")
lines.append("2. 每个数据工作表中的每一行（一个知识点/条目），拆成一个独立工作表：")
lines.append("   - 工作表名为「序号_标题」，例如 `01_风险管理流程与处置`；")
lines.append("   - 每个文件的第一张表为 `目录`，列出该文件全部条目、分组、优先级、学习状态，可点击跳转。")
lines.append("3. 重复列去重：`考试领域`、`领域权重`、`知识模块` 三列在每行中重复出现，已从明细表中去掉；")
lines.append("   每个条目工作表顶部只保留一次（如「考试领域：… ｜ 领域权重：… ｜ 知识模块：…」），")
lines.append("   目录中也以它们作为分组信息。辅助表没有这三列，分组列显示标题本身。")
lines.append("4. `00_学习导航` 属于导航页，未按行拆分，保留原样为一个工作表。")
lines.append("5. 拆分不改变内容：每个条目工作表的字段与主工作簿逐字段一致，字段名为 A 列，内容在 B–D 列合并单元格。")
lines.append("")

lines += ["二、使用方式", "-" * 12]
lines.append("1. 先用 `00_学习导航.xlsx` 看领域权重、学习目标与建议掌握内容，确定学习顺序。")
lines.append("2. 进入某一领域文件，在 `目录` 中按优先级筛选；点击条目名直接跳到对应工作表。")
lines.append("3. 每个条目工作表顶部是分组信息，下面是该条目的全部字段：功能说明、L5 技术原理、关键配置/术语、")
lines.append("   典型业务场景、考试判断点、易混淆概念/区别、范围/版本备注、学习状态、个人笔记。")
lines.append("4. `学习状态` 在各工作表中独立维护；跨文件汇总进度时，请以主工作簿为准。")
lines.append("5. 文件较多时，用文件名前缀（01、02…）定位领域，用 `目录` 表定位条目。")
lines.append("")

lines += ["三、文件清单", "-" * 12]
for s in wb.sheetnames:
    ws = wb[s]
    n = sum(1 for r in ws.iter_rows(min_row=2, values_only=True)
            if any(v is not None and str(v).strip() for v in r))
    if s == "00_学习导航":
        lines.append("  " + pad(s + ".xlsx", 36) + "原导航页（不拆分）")
    else:
        lines.append("  " + pad(s + ".xlsx", 36)
                     + f"{n} 个条目，拆为 1 张目录 + {n} 张工作表")
lines.append("")
lines.append(f"生成日期：{__import__('datetime').date.today().isoformat()}")
open(os.path.join(OUTDIR, "README.txt"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
print("wrote", os.path.join(OUTDIR, "README.txt"))
