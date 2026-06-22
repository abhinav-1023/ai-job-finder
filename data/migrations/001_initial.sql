create table if not exists profiles (

    id uuid primary key default gen_random_uuid(),

    full_name text,

    email text unique,

    created_at timestamp with time zone default now()

);

create table if not exists resumes (

    id uuid primary key default gen_random_uuid(),

    profile_id uuid references profiles(id) on delete cascade,

    resume_name text,

    resume_text text,

    uploaded_at timestamp with time zone default now()

);

create table if not exists settings (

    id uuid primary key default gen_random_uuid(),

    profile_id uuid references profiles(id) on delete cascade,

    preferred_roles text[],

    preferred_locations text[],

    minimum_salary integer,

    experience integer,

    notify_match integer default 85

);

create table if not exists jobs (

    id uuid primary key default gen_random_uuid(),

    company text,

    title text,

    location text,

    salary text,

    url text,

    description text,

    source text,

    created_at timestamp with time zone default now()

);

create table if not exists applications (

    id uuid primary key default gen_random_uuid(),

    profile_id uuid references profiles(id) on delete cascade,

    job_id uuid references jobs(id) on delete cascade,

    status text,

    applied_at timestamp with time zone default now()

);