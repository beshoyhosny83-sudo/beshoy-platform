create temp table if not exists _bank as select data from public.bh_exam_bank where course = 'html';
grant select on _bank to authenticated;
grant insert, select on _out to authenticated;
create temp table if not exists _out (step text, payload jsonb);

set role authenticated;
set request.jwt.claims = '{"sub":"8fc3ad98-3f0b-4caa-ae6d-2e652d9213fd","role":"authenticated"}';

do $$
declare
  s jsonb;
  att uuid;
  pay jsonb := '{}'::jsonb;
  q jsonb;
  qid int;
  bank jsonb;
  correct_text text;
  pos int;
  res jsonb;
  n int := 0;
begin
  select data into bank from _bank limit 1;
  s := public.bh_start_exam('html', 25);
  att := (s->>'attempt')::uuid;
  insert into _out values ('attempt', to_jsonb(att::text));
  for q in select * from jsonb_array_elements(s->'questions') loop
    qid := (q->>'id')::int;
    correct_text := bank->qid->'o'->>((bank->qid->>'a')::int);
    select t.ord - 1 into pos
      from jsonb_array_elements(q->'o') with ordinality as t(val, ord)
     where t.val #>> '{}' = correct_text
     limit 1;
    if pos is null then n := n + 1; else pay := pay || jsonb_build_object(qid::text, pos); end if;
  end loop;
  insert into _out values ('unmatched', to_jsonb(n));
  begin
    res := public.bh_submit_exam(att, pay);
    insert into _out values ('submit', res);
  exception when others then
    insert into _out values ('submit_error', to_jsonb(sqlerrm));
    return;
  end;
  begin
    res := public.bh_claim_certificate(att, 'طالب تجربة ٢');
    insert into _out values ('claim', res);
  exception when others then
    insert into _out values ('claim_error', to_jsonb(sqlerrm));
  end;
end $$;

reset role;
select step, payload from _out order by step;
