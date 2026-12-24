-- جداول الداشبورد: نتائج الكويزات ونسبة مشاهدة الفيديو
create table if not exists public.bh_quiz_results (
  user_id uuid not null references auth.users(id) on delete cascade,
  course text not null,
  lesson int not null,
  score int not null default 0,
  total int not null default 0,
  updated_at timestamptz not null default now(),
  primary key (user_id, course, lesson)
);

create table if not exists public.bh_video_progress (
  user_id uuid not null references auth.users(id) on delete cascade,
  course text not null,
  lesson int not null,
  pct int not null default 0,
  updated_at timestamptz not null default now(),
  primary key (user_id, course, lesson)
);

alter table public.bh_quiz_results enable row level security;
alter table public.bh_video_progress enable row level security;

drop policy if exists "own quiz rows" on public.bh_quiz_results;
create policy "own quiz rows" on public.bh_quiz_results
  for all to authenticated
  using (auth.uid() = user_id) with check (auth.uid() = user_id);

drop policy if exists "own video rows" on public.bh_video_progress;
create policy "own video rows" on public.bh_video_progress
  for all to authenticated
  using (auth.uid() = user_id) with check (auth.uid() = user_id);

grant select, insert, update on public.bh_quiz_results to authenticated;
grant select, insert, update on public.bh_video_progress to authenticated;
revoke all on public.bh_quiz_results from anon;
revoke all on public.bh_video_progress from anon;
