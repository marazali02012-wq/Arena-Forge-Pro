// Empty isolated Supabase project only. Generate SQL without connecting.
const migration=require('./migration.cjs');
const fixture=`CREATE TABLE public.player_profiles(id uuid primary key default gen_random_uuid(),created_at timestamptz,user_id uuid unique,nickname text,level int,coins int,save_data jsonb);
CREATE TABLE public.afp_mode_matches(id uuid primary key default gen_random_uuid(),mode_id text not null,server_room_id text unique not null,status text,protocol_version int,build_id text not null,verified boolean,result_json jsonb,created_at timestamptz,started_at timestamptz,finished_at timestamptz);
CREATE TABLE public.afp_mode_match_players(match_id uuid,user_id uuid,seat smallint not null check(seat between 1 and 6),joined_at timestamptz,left_at timestamptz,unique(match_id,seat),primary key(match_id,user_id));`;
const assertions=`DO $test$
DECLARE a uuid:=gen_random_uuid(); b uuid:=gen_random_uuid(); r uuid:=gen_random_uuid();
BEGIN
INSERT INTO public.player_profiles(user_id,level,coins,save_data,server_managed) SELECT u,1,0,'{"level":1,"credits":0}',true FROM unnest(array[a,b]) u;
IF public.afp_native_finish(r,'flag',array[a,b],2,array[0,0],array[0,2])<>2 THEN RAISE EXCEPTION 'first failed'; END IF;
IF public.afp_native_finish(r,'flag',array[a,b],2,array[0,0],array[0,2])<>0 THEN RAISE EXCEPTION 'duplicate'; END IF;
IF (select count(*) from public.afp_mode_receipts)<>2 THEN RAISE EXCEPTION 'receipt count'; END IF;
END $test$;`;
process.stdout.write(migration('check').replace(/^BEGIN;/,()=> 'BEGIN;\n'+fixture)
 .replace(' ROLLBACK;',()=>assertions+'\n ROLLBACK;'));
