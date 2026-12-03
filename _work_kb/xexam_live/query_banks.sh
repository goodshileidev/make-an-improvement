# 用法：ssh ai-dev-server 'docker run --rm -i --tmpfs /tmp:rw,mode=1777 -v xexam_backend_data:/data alpine:3.21 sh -s' < query_banks.sh > after.json
# 只读：输出各题库题数、旧式题库（legacy_ids=1）的题号、全部题号，供 legacy_to_scoped.py 使用。
set -e
apk add --no-cache -q sqlite >/dev/null 2>&1
adduser -D -H -u 10001 app 2>/dev/null || true
cat > /tmp/q.sql <<'SQL'
select json_object(
 'banks',(select json_group_array(json_object('id',id,'name',name,'legacy',legacy_ids,'owner',owner_id,'n',(select count(*) from questions q where q.bank_id=b.id),'active',(select count(*) from questions q where q.bank_id=b.id and active=1))) from banks b),
 'legacy_q',(select json_group_array(json_object('id',id,'bank',bank_id)) from questions where bank_id in (select id from banks where legacy_ids=1)),
 'all_ids',(select json_group_array(id) from questions),
 'stats_refs',(select count(*) from user_stats where question_id in (select id from questions where bank_id in (select id from banks where legacy_ids=1))),
 'attempt_refs',(select count(*) from attempt_items where question_id in (select id from questions where bank_id in (select id from banks where legacy_ids=1))),
 'user_banks',(select json_group_array(json_object('u',user_id,'b',bank_id)) from user_banks),
 'imports',(select json_group_array(json_object('id',id,'at',at,'file',filename,'added',added,'bank',bank_id)) from imports where id > (select max(id)-3 from imports)));
SQL
chmod 644 /tmp/q.sql
su app -s /bin/sh -c 'sqlite3 -readonly /data/xexam.db < /tmp/q.sql'
