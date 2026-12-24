-- خلط الاختيارات على السيرفر: كل طالب يشوف ترتيب مختلف، والإجابة الصح مكانها مش ثابت
alter table public.bh_exam_attempts add column if not exists perms jsonb;

create or replace function public.bh_start_exam(p_course text, p_count int default 25)
returns jsonb
language plpgsql
security definer
set search_path = public
as $$
declare
  v_uid uuid := auth.uid();
  v_bank jsonb;
  v_total int;
  v_idx int[];
  v_out jsonb := '[]'::jsonb;
  v_perms jsonb := '[]'::jsonb;
  v_i int;
  v_j int;
  v_q jsonb;
  v_opts jsonb;
  v_n int;
  v_perm int[];
  v_shuffled jsonb;
  v_attempt uuid;
begin
  if v_uid is null then raise exception 'AUTH_REQUIRED'; end if;
  select data into v_bank from public.bh_exam_bank where course = p_course;
  if v_bank is null then raise exception 'NO_BANK'; end if;
  v_total := jsonb_array_length(v_bank);
  if v_total = 0 then raise exception 'NO_BANK'; end if;
  select array_agg(i order by random()) into v_idx from generate_series(0, v_total - 1) as i;
  v_idx := v_idx[1:least(coalesce(p_count, 25), v_total)];
  for v_i in 1 .. array_length(v_idx, 1) loop
    v_q := v_bank -> v_idx[v_i];
    v_opts := v_q -> 'o';
    v_n := jsonb_array_length(v_opts);
    select array_agg(k order by random()) into v_perm from generate_series(0, v_n - 1) as k;
    v_shuffled := '[]'::jsonb;
    for v_j in 1 .. v_n loop
      v_shuffled := v_shuffled || jsonb_build_array(v_opts -> v_perm[v_j]);
    end loop;
    v_perms := v_perms || jsonb_build_array(to_jsonb(v_perm));
    v_out := v_out || jsonb_build_array(jsonb_build_object(
      'n', v_i,
      'id', v_idx[v_i],
      'q', v_q -> 'q',
      'o', v_shuffled
    ));
  end loop;
  insert into public.bh_exam_attempts (user_id, course, question_ids, perms)
  values (v_uid, p_course, v_idx, v_perms)
  returning id into v_attempt;
  return jsonb_build_object('attempt', v_attempt, 'questions', v_out);
end;
$$;

create or replace function public.bh_submit_exam(p_attempt uuid, p_answers jsonb)
returns jsonb
language plpgsql
security definer
set search_path = public
as $$
declare
  v_uid uuid := auth.uid();
  v_rec public.bh_exam_attempts;
  v_bank jsonb;
  v_score int := 0;
  v_total int;
  v_i int;
  v_k int;
  v_qid int;
  v_pick int;
  v_right int;
  v_perm int[];
  v_shown_right int;
  v_passed boolean;
  v_wrong jsonb := '[]'::jsonb;
begin
  if v_uid is null then raise exception 'AUTH_REQUIRED'; end if;
  select * into v_rec from public.bh_exam_attempts where id = p_attempt and user_id = v_uid;
  if v_rec.id is null then raise exception 'NO_ATTEMPT'; end if;
  if v_rec.finished_at is not null then
    return jsonb_build_object('score', v_rec.score, 'total', v_rec.total, 'passed', v_rec.passed, 'repeat', true);
  end if;
  select data into v_bank from public.bh_exam_bank where course = v_rec.course;
  v_total := array_length(v_rec.question_ids, 1);
  for v_i in 1 .. v_total loop
    v_qid := v_rec.question_ids[v_i];
    v_right := (v_bank -> v_qid ->> 'a')::int;
    if v_rec.perms is null then
      v_shown_right := v_right;
    else
      v_perm := array(select jsonb_array_elements_text(v_rec.perms -> (v_i - 1))::int);
      -- array_position بيرجع فهرس ١-based، والعميل بيبعت فهرس ٠-based
      v_shown_right := array_position(v_perm, v_right) - 1;
    end if;
    v_pick := null;
    if p_answers ? v_qid::text then v_pick := (p_answers ->> v_qid::text)::int; end if;
    if v_pick is not null and v_pick = v_shown_right then
      v_score := v_score + 1;
    else
      v_wrong := v_wrong || jsonb_build_array(jsonb_build_object('id', v_qid, 'right', v_shown_right, 'why', v_bank -> v_qid -> 'w'));
    end if;
  end loop;
  v_passed := v_score::numeric >= (v_total * 0.7);
  update public.bh_exam_attempts
     set finished_at = now(), score = v_score, total = v_total, passed = v_passed
   where id = p_attempt;
  return jsonb_build_object('score', v_score, 'total', v_total, 'passed', v_passed, 'wrong', v_wrong);
end;
$$;

revoke execute on function public.bh_start_exam(text, int) from anon;
revoke execute on function public.bh_submit_exam(uuid, jsonb) from anon;
