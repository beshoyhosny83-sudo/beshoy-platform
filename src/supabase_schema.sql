-- منصة بيشوي حسني فور بروجرامينج — سكيما قاعدة البيانات
-- شغّل الملف ده كامل في SQL Editor جوه مشروع المنصة بس.

-- 1) تقدم الطالب: صف لكل (طالب، كورس، درس)
create table if not exists public.bh_progress (
  user_id uuid not null references auth.users(id) on delete cascade,
  course text not null,
  lesson int not null,
  updated_at timestamptz not null default now(),
  primary key (user_id, course, lesson)
);
alter table public.bh_progress enable row level security;
drop policy if exists bh_progress_select_own on public.bh_progress;
drop policy if exists bh_progress_insert_own on public.bh_progress;
drop policy if exists bh_progress_update_own on public.bh_progress;
drop policy if exists bh_progress_delete_own on public.bh_progress;
create policy bh_progress_select_own on public.bh_progress for select using (auth.uid() = user_id);
create policy bh_progress_insert_own on public.bh_progress for insert with check (auth.uid() = user_id);
create policy bh_progress_update_own on public.bh_progress for update using (auth.uid() = user_id) with check (auth.uid() = user_id);
create policy bh_progress_delete_own on public.bh_progress for delete using (auth.uid() = user_id);

-- 2) الشهادات: رقم الشهادة هو المفتاح، والتحقق متاح لأي حد بالرقم
create table if not exists public.bh_certificates (
  cert_no text primary key,
  user_id uuid references auth.users(id) on delete set null,
  course text not null,
  full_name text not null,
  issued_at date not null default current_date,
  created_at timestamptz not null default now()
);
alter table public.bh_certificates enable row level security;
drop policy if exists bh_cert_select_all on public.bh_certificates;
drop policy if exists bh_cert_insert_own on public.bh_certificates;
create policy bh_cert_select_all on public.bh_certificates for select using (true);
create policy bh_cert_insert_own on public.bh_certificates for insert with check (auth.uid() = user_id);
create index if not exists bh_cert_user_idx on public.bh_certificates (user_id);

-- 3) ملفات الطلبة: الاسم اللي بيظهر في الترتيب
create table if not exists public.bh_profiles (
  user_id uuid primary key references auth.users(id) on delete cascade,
  full_name text not null default 'طالب',
  updated_at timestamptz not null default now()
);
alter table public.bh_profiles enable row level security;
drop policy if exists bh_profiles_select_all on public.bh_profiles;
drop policy if exists bh_profiles_insert_own on public.bh_profiles;
drop policy if exists bh_profiles_update_own on public.bh_profiles;
create policy bh_profiles_select_all on public.bh_profiles for select using (true);
create policy bh_profiles_insert_own on public.bh_profiles for insert with check (auth.uid() = user_id);
create policy bh_profiles_update_own on public.bh_profiles for update using (auth.uid() = user_id) with check (auth.uid() = user_id);

-- 4) لوحة الصدارة: دالة بترجع الترتيب بالاسم وعدد الدروس (من غير أي بيانات خاصة)
create or replace function public.bh_leaderboard(limit_n int default 20)
returns table(user_id uuid, full_name text, lessons bigint)
language sql
security definer
set search_path = public
as $$
  select p.user_id,
         coalesce(pr.full_name, 'طالب') as full_name,
         count(*)::bigint as lessons
  from public.bh_progress p
  left join public.bh_profiles pr on pr.user_id = p.user_id
  group by p.user_id, pr.full_name
  order by lessons desc, p.user_id
  limit coalesce(limit_n, 20);
$$;
grant execute on function public.bh_leaderboard(int) to anon, authenticated;
grant usage on schema public to anon, authenticated;
grant select, insert, update, delete on public.bh_progress to authenticated;
grant select, insert, update on public.bh_certificates to authenticated;
grant select on public.bh_certificates to anon;
grant select, insert, update on public.bh_profiles to authenticated;
grant select on public.bh_profiles to anon;
grant execute on function public.bh_leaderboard(int) to anon, authenticated;

-- جدول «عرّفني لما ينزل»: إيميل + الكورس + التاريخ، ومفيش قراءة للزوار
create table if not exists public.bh_notify (
  id bigserial primary key,
  email text not null,
  course text not null,
  created_at timestamptz not null default now(),
  constraint bh_notify_email_course unique (email, course)
);
alter table public.bh_notify enable row level security;
drop policy if exists bh_notify_insert on public.bh_notify;
create policy bh_notify_insert on public.bh_notify for insert to anon, authenticated with check (true);
grant insert on public.bh_notify to anon, authenticated;
grant usage, select on sequence public.bh_notify_id_seq to anon, authenticated;
