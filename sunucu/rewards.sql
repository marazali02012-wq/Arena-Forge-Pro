-- Server-approved entitlements only. The caller chooses a key, never an amount or recipient.
BEGIN;
CREATE TABLE public.afp_reward_grants(
 user_id uuid NOT NULL REFERENCES public.player_profiles(user_id) ON DELETE CASCADE,
 source text NOT NULL CHECK(source IN ('pass','road','event','chest','team','mode')),
 source_key text NOT NULL CHECK(length(source_key) BETWEEN 1 AND 160),
 items jsonb NOT NULL CHECK(jsonb_typeof(items)='array' AND jsonb_array_length(items) BETWEEN 1 AND 64),
 room_id text REFERENCES public.afp_mode_matches(server_room_id),
 expires_at timestamptz, claimed_at timestamptz, receipt uuid UNIQUE,
 PRIMARY KEY(user_id,source,source_key),
 CHECK(source NOT IN ('mode','team') OR room_id IS NOT NULL),
 CHECK((claimed_at IS NULL)=(receipt IS NULL))
);
CREATE UNIQUE INDEX afp_one_room_payment ON public.afp_reward_grants(user_id,room_id) WHERE room_id IS NOT NULL;
ALTER TABLE public.afp_reward_grants ENABLE ROW LEVEL SECURITY;
REVOKE ALL ON public.afp_reward_grants FROM PUBLIC,anon,authenticated,service_role;
GRANT SELECT,INSERT(user_id,source,source_key,items,room_id,expires_at) ON public.afp_reward_grants TO service_role;

CREATE FUNCTION public.afp_claim_grant(p_source text,p_key text,p_revision bigint)
RETURNS jsonb LANGUAGE plpgsql SECURITY DEFINER SET search_path=pg_catalog AS $$
DECLARE uid uuid:=auth.uid(); g public.afp_reward_grants; p public.player_profiles;
 data jsonb; item jsonb; kind text; unit text; qty int; path text[]; slots jsonb;
 slot int; amount int; token uuid:=gen_random_uuid(); rev bigint; tier int; track text;
BEGIN
 IF uid IS NULL THEN RAISE EXCEPTION 'authentication_required'; END IF;
 SELECT * INTO g FROM public.afp_reward_grants WHERE user_id=uid AND source=p_source AND source_key=p_key FOR UPDATE;
 IF NOT FOUND THEN RAISE EXCEPTION 'entitlement_required'; END IF;
 IF g.receipt IS NOT NULL THEN RETURN jsonb_build_object('applied',false,'receipt',g.receipt); END IF;
 IF g.expires_at<=clock_timestamp() THEN RAISE EXCEPTION 'expired_reward'; END IF;
 IF g.room_id IS NOT NULL AND NOT EXISTS (
   SELECT FROM public.afp_mode_matches m JOIN public.afp_mode_match_players s ON s.match_id=m.id
   WHERE m.server_room_id=g.room_id AND m.verified AND m.status='finished' AND s.user_id=uid
   AND m.mode_id IN ('colossus','boss','tower','campaign','arena','sky','secret','flag','dark')
   AND (m.result_json->>'kind' IS DISTINCT FROM 'four_seat' OR
        (m.mode_id='colossus' AND m.result_json->'ranked'='true'::jsonb AND s.seat BETWEEN 1 AND 4))
   AND (p_source<>'team' OR (m.mode_id='colossus' AND m.result_json->>'kind'='four_seat'
     AND m.result_json->>'ranked'='true' AND s.seat BETWEEN 1 AND 4
     AND m.result_json->>'winner'=CASE WHEN s.seat<=2 THEN 'A' ELSE 'B' END))
 ) THEN RAISE EXCEPTION 'verified_participation_required'; END IF;
 SELECT * INTO STRICT p FROM public.player_profiles WHERE user_id=uid FOR UPDATE;
 IF p.save_revision IS DISTINCT FROM p_revision OR p.save_data->'credits' IS DISTINCT FROM to_jsonb(p.coins)
   OR p.coins IS NULL THEN RAISE EXCEPTION 'stale_profile' USING ERRCODE='PT409'; END IF;
 data:=p.save_data;
 IF p_source='road' THEN
   tier:=p_key::int;
   IF tier<0 OR tier::text<>p_key OR NOT EXISTS(SELECT FROM public.afp_player_trophies WHERE user_id=uid AND trophies>=tier)
   THEN RAISE EXCEPTION 'trophies_required'; END IF;
   IF coalesce(data->'trophyRewardsClaimed','[]') @> jsonb_build_array(tier) THEN RAISE EXCEPTION 'already_claimed'; END IF;
   data:=jsonb_set(data,'{trophyRewardsClaimed}',coalesce(data->'trophyRewardsClaimed','[]')||jsonb_build_array(tier));
 ELSIF p_source='pass' THEN
   track:=split_part(p_key,':',2);tier:=split_part(p_key,':',3)::int;
   IF track NOT IN ('free','premium') OR tier NOT BETWEEN 1 AND 30 OR
      p_key IS DISTINCT FROM ((data#>>'{seasonPass,season}')||':'||track||':'||tier)
   THEN RAISE EXCEPTION 'invalid_pass'; END IF;
   path:=ARRAY['seasonPass',CASE WHEN track='free' THEN 'claimedFree' ELSE 'claimedPremium' END];
   IF coalesce(data#>path,'[]') @> jsonb_build_array(tier) THEN RAISE EXCEPTION 'already_claimed'; END IF;
   data:=jsonb_set(data,path,coalesce(data#>path,'[]')||jsonb_build_array(tier));
 END IF;
 FOR item IN SELECT value FROM jsonb_array_elements(g.items) LOOP
   kind:=item->>'kind'; unit:=item->>'unit';qty:=(item->>'amount')::int;
   IF kind='chest' THEN
     IF coalesce(item->>'type','') NOT IN ('small','battle','epic') THEN RAISE EXCEPTION 'invalid_chest'; END IF;
     slots:=coalesce(data->'battleChests','[]');
     IF jsonb_typeof(slots)<>'array' OR jsonb_array_length(slots)>4 THEN RAISE EXCEPTION 'invalid_slots'; END IF;
     SELECT n INTO slot FROM generate_series(0,3) n WHERE coalesce(slots->n,'null')='null' ORDER BY n LIMIT 1;
     IF slot IS NULL THEN
       IF p_source<>'pass' THEN RAISE EXCEPTION 'chest_slots_full'; END IF;
       kind:='credits';qty:=175;
     ELSE
       slots:=jsonb_set(slots,ARRAY[slot::text],jsonb_build_object('id',gen_random_uuid(),'type',item->>'type',
         'earnedAt',floor(extract(epoch FROM now())*1000),'startedAt',0,'readyAt',0,'source',p_source));
       data:=jsonb_set(data,'{battleChests}',slots);CONTINUE;
     END IF;
   END IF;
   IF qty IS NULL OR qty NOT BETWEEN 1 AND 999999 THEN RAISE EXCEPTION 'invalid_quantity'; END IF;
   CASE kind
     WHEN 'credits' THEN path:='{credits}';
     WHEN 'dust' THEN path:='{relicDust}';
     WHEN 'shard' THEN
       IF unit IS NULL OR unit !~ '^[a-z][a-z0-9_]{0,79}$' THEN RAISE EXCEPTION 'invalid_unit'; END IF;
       IF NOT data?'shards' THEN data:=jsonb_set(data,'{shards}','{}'); END IF;
       IF jsonb_typeof(data->'shards')<>'object' THEN RAISE EXCEPTION 'invalid_inventory'; END IF;
       path:=ARRAY['shards',unit];
     ELSE RAISE EXCEPTION 'invalid_item';
   END CASE;
   amount:=coalesce((data#>>path)::int,0);
   IF amount NOT BETWEEN 0 AND 999999 THEN RAISE EXCEPTION 'invalid_balance'; END IF;
   data:=jsonb_set(data,path,to_jsonb(least(999999,amount+qty)));
 END LOOP;
 UPDATE public.player_profiles SET coins=(data->>'credits')::int,save_data=data WHERE user_id=uid RETURNING save_revision INTO rev;
 UPDATE public.afp_reward_grants SET claimed_at=clock_timestamp(),receipt=token WHERE user_id=uid AND source=p_source AND source_key=p_key;
 RETURN jsonb_build_object('applied',true,'receipt',token,'revision',rev);
END $$;
REVOKE ALL ON FUNCTION public.afp_claim_grant(text,text,bigint) FROM PUBLIC,anon;
GRANT EXECUTE ON FUNCTION public.afp_claim_grant(text,text,bigint) TO authenticated;
COMMIT;
