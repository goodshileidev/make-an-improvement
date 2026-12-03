# 用法：ssh ai-dev-server 'docker run --rm -i --tmpfs /tmp:rw,mode=1777 -v xexam_backend_data:/data alpine:3.21 sh -s' < backup_db.sh > 备份.db
# 用 SQLite .backup 取线上库的一致副本（含 WAL 中未合并的修改），只经 tmpfs 中转，不在 159 上落地。备份含 admin 密码哈希，不要外传。
set -e
apk add --no-cache -q sqlite >/dev/null 2>&1
adduser -D -H -u 10001 app 2>/dev/null || true
su app -s /bin/sh -c 'sqlite3 /data/xexam.db ".backup /tmp/xexam.db"' >&2
echo "integrity: $(sqlite3 /tmp/xexam.db 'PRAGMA integrity_check;')" >&2
cat /tmp/xexam.db
