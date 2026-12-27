-- 2027 LIFE cloud announcements — run in Supabase SQL Editor.
-- Step 1: create an Auth user manually in Authentication -> Users.
-- Step 2: after running this SQL, copy that user's UUID and run the INSERT at the bottom.

create extension if not exists pgcrypto;

create table if not exists public.admin_users (
  user_id uuid primary key references auth.users(id) on delete cascade,
  created_at timestamptz not null default now()
);

create table if not exists public.announcements (
  id uuid primary key default gen_random_uuid(),
  title text not null check (char_length(title) between 1 and 100),
  body text not null check (char_length(body) between 1 and 1200),
  image_url text,
  button_text text,
  button_url text,
  starts_at timestamptz,
  ends_at timestamptz,
  published boolean not null default false,
  created_at timestamptz not null default now(),
  constraint valid_announcement_window check (starts_at is null or ends_at is null or ends_at > starts_at)
);

alter table public.admin_users enable row level security;
alter table public.announcements enable row level security;

-- A signed-in user can only read their own admin membership row.
drop policy if exists "admins_read_own_membership" on public.admin_users;
create policy "admins_read_own_membership" on public.admin_users
for select to authenticated using (user_id = (select auth.uid()));

-- Everyone can read published announcements; scheduling is checked by the app.
drop policy if exists "public_read_published_announcements" on public.announcements;
create policy "public_read_published_announcements" on public.announcements
for select to anon, authenticated using (published = true or exists (
  select 1 from public.admin_users au where au.user_id = (select auth.uid())
));

-- Only a user explicitly listed in admin_users can create announcements.
drop policy if exists "admins_insert_announcements" on public.announcements;
create policy "admins_insert_announcements" on public.announcements
for insert to authenticated with check (exists (
  select 1 from public.admin_users au where au.user_id = (select auth.uid())
));

drop policy if exists "admins_update_announcements" on public.announcements;
create policy "admins_update_announcements" on public.announcements
for update to authenticated using (exists (
  select 1 from public.admin_users au where au.user_id = (select auth.uid())
)) with check (exists (
  select 1 from public.admin_users au where au.user_id = (select auth.uid())
));

drop policy if exists "admins_delete_announcements" on public.announcements;
create policy "admins_delete_announcements" on public.announcements
for delete to authenticated using (exists (
  select 1 from public.admin_users au where au.user_id = (select auth.uid())
));

grant select on public.admin_users to anon, authenticated;
grant select on public.announcements to anon, authenticated;
grant insert, update, delete on public.announcements to authenticated;

-- AFTER creating your admin user in Supabase Auth, replace the email below and run:
-- insert into public.admin_users(user_id)
-- select id from auth.users where email = 'YOUR_ADMIN_EMAIL'
-- on conflict (user_id) do nothing;
