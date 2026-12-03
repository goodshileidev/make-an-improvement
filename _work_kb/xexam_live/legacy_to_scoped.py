"""把 `xexam-backend import` 建出的旧式题库（legacy_ids=1，题号是未加题库前缀的解析器 id）
改成网页「新建题库」导入的样子（legacy_ids=0，题号 = sha1("xexam-bank:{题库id}\n{解析器id}") 前 12 位）。

用法：python3 legacy_to_scoped.py <query_banks.sh 的输出.json> <题库id> <题数> <输出.sh>
输出的 .sh 交给 alpine 容器执行（见 BRIEF.md 第六节第 6 步）；整个转换在一个事务里，任何校验不过都会回滚。
"""
import json, sys, hashlib
src, bank, expect, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
d = json.load(open(src))
olds = [q["id"] for q in d["legacy_q"] if q["bank"] == bank]
assert len(olds) == expect, (len(olds), expect)
assert d["stats_refs"] == 0 and d["attempt_refs"] == 0
new = {o: hashlib.sha1(f"xexam-bank:{bank}\n{o}".encode()).hexdigest()[:12] for o in olds}
assert len(set(new.values())) == expect, "new ids not unique"
others = set(d["all_ids"])
assert not (set(new.values()) & others), "new id collides with existing id"
L = [".bail on", "PRAGMA busy_timeout=10000;", "BEGIN IMMEDIATE;",
     "CREATE TEMP TABLE g(x INTEGER CHECK (x=1));",
     "CREATE TEMP TABLE m(old TEXT PRIMARY KEY, new TEXT NOT NULL UNIQUE);"]
L += [f"INSERT INTO m VALUES('{o}','{n}');" for o, n in new.items()]
L += [f"INSERT INTO g SELECT (SELECT legacy_ids FROM banks WHERE id={bank})=1 AND (SELECT count(*) FROM questions WHERE bank_id={bank})={expect} AND (SELECT count(*) FROM banks WHERE legacy_ids=1)=1;",
      f"UPDATE questions SET id=(SELECT new FROM m WHERE m.old=questions.id) WHERE bank_id={bank} AND id IN (SELECT old FROM m);",
      f"INSERT INTO g SELECT changes()={expect};",
      f"UPDATE banks SET legacy_ids=0 WHERE id={bank} AND legacy_ids=1;",
      "INSERT INTO g SELECT changes()=1;",
      f"INSERT INTO g SELECT (SELECT count(*) FROM questions q JOIN m ON q.id=m.new WHERE q.bank_id={bank})={expect};",
      "INSERT INTO g SELECT (SELECT count(*) FROM banks WHERE legacy_ids=1)=0;",
      "COMMIT;",
      f"SELECT 'ok bank {bank}: legacy='||legacy_ids||' questions='||(SELECT count(*) FROM questions WHERE bank_id={bank}) FROM banks WHERE id={bank};",
      "PRAGMA integrity_check;"]
sql = "\n".join(L) + "\n"
open(out, "w").write("\n".join([
    "set -e",
    "apk add --no-cache -q sqlite >/dev/null 2>&1",
    "adduser -D -H -u 10001 app 2>/dev/null || true",
    "cat > /tmp/c.sql <<'SQLEOF'", sql + "SQLEOF",
    "chmod 644 /tmp/c.sql",
    "su app -s /bin/sh -c 'sqlite3 /data/xexam.db < /tmp/c.sql'",
]) + "\n")
print(f"bank {bank}: {expect} ids, sample {olds[0]} -> {new[olds[0]]}")
