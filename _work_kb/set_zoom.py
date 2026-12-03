"""把 xlsx 内所有工作表的 sheetView 缩放设为指定比例（默认 200%）。

直接改写 xl/worksheets/sheet*.xml，不经 openpyxl 重写，保留样式与冻结窗格。
用法：python3 -I set_zoom.py <目录或文件>... [--zoom 200]
"""
import os, re, sys, zipfile, shutil, tempfile

args = sys.argv[1:]
zoom = "200"
if "--zoom" in args:
    i = args.index("--zoom")
    zoom = args[i + 1]
    del args[i:i + 2]

def files(paths):
    for p in paths:
        if os.path.isdir(p):
            for root, _, names in os.walk(p):
                for n in names:
                    if n.endswith(".xlsx") and not n.startswith("~$"):
                        yield os.path.join(root, n)
        elif p.endswith(".xlsx"):
            yield p

def patch(tag):
    tag = re.sub(r'\s(zoomScale|zoomScaleNormal)="\d+"', "", tag)
    end = "/>" if tag.endswith("/>") else ">"
    return tag[: -len(end)] + f' zoomScale="{zoom}" zoomScaleNormal="{zoom}"' + end

n_files = n_sheets = 0
for path in files(args):
    fd, tmp = tempfile.mkstemp(suffix=".xlsx", dir=os.path.dirname(path))
    os.close(fd)
    with zipfile.ZipFile(path) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if re.fullmatch(r"xl/worksheets/sheet\d+\.xml", item.filename):
                xml = data.decode("utf-8")
                xml, k = re.subn(r"<sheetView\b[^>]*?/?>", lambda m: patch(m.group(0)), xml)
                n_sheets += k
                data = xml.encode("utf-8")
            zout.writestr(item, data)
    shutil.move(tmp, path)
    n_files += 1
print(f"zoom={zoom}% files={n_files} sheets={n_sheets}")
