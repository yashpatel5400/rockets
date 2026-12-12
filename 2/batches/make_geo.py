"""Writes 2/batches/geo-*.json (RISK 2-GEO). Run: python3 2/batches/make_geo.py"""
import json, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
B = os.path.join(ROOT, "2", "batches")
ASC = open(os.path.join(ROOT, "2", "flight", "ascent_3s_v1.py")).read()
BOO = open(os.path.join(ROOT, "2", "flight", "booster_uav_v1.py")).read()
ROCKET, POD, POD_D, EDGE = "uzay_geo_lifter_1", "uzay_geo_pod_1", "uzay_geo_pod_1d", "edge-40594"

def w(name, obj):
    json.dump(obj, open(os.path.join(B, name), "w"), indent=1)

w("geo-0-upload.json", {
    "_readme": "RISK 2-GEO step 0 (free, any time before step 5): upload the 3-stage ascent program. Same source as the stand run in geo-1. Expect: compiled gnc-* id; post it.",
    "actions": [{"kind": "upload_flight_software", "name": "uzay_ascent_3s_v1", "phase": "ascent", "source": ASC}]})

w("geo-1-stand.json", {
    "_readme": "RISK 2-GEO step 1 ($2,000, sent once, never auto-retried): POST /v1/company/test-stand/flight with the 'body' below exactly. Nominal (no seed), live wind. Pass: outcome success (orbit), periapsis >= 150 km, remaining fuel (stage 3) >= 46 t. Twin: 30/30, 188-190 km periapsis, 49.6-50.6 t left (5,289-5,356 m/s with 12.9 t). 40-46 t: stop, post the result, Claude decides. A 400 (compile/field error) costs $0.",
    "endpoint": "POST /v1/company/test-stand/flight",
    "body": {"blueprint_id": "bp-39579", "phase": "ascent", "spaceport_id": "earth_tanegashima", "launch_azimuth_deg": 134.0,
             "payload_mass_t": 12.9, "script": ASC, "booster_script": BOO}})

w("geo-2-build-rocket.json", {
    "_readme": "RISK 2-GEO step 2, only after the stand passes. Expect about $345,012 (list $383,347 x 0.90; no matching recovered core, so no stage-1 discount). Stop if over $360,000 (it is a fresh build: nothing to undo; post the receipt). Post the asm id.",
    "actions": [{"kind": "build_assembly", "blueprint_id": "bp-39579", "node_id": "earth_tanegashima", "label": ROCKET, "insured": False}]})

w("geo-3-build-pod.json", {
    "_readme": "RISK 2-GEO step 3. uzay_pod_p2 packed, 12.9 t, expect $199,800. One pod only: two (25.8 t) exceed the rocket's 18 t cargo capacity and leave only 3.4 km/s.",
    "actions": [{"kind": "build_assembly", "blueprint_id": "bp-39896", "node_id": "earth_tanegashima", "label": POD, "packed": True, "insured": False}]})

w("geo-4-propellant.json", {
    "_readme": "RISK 2-GEO step 4. Full load is LOX 819.8 / LCH4 143.0 / LH2 52.2 (= 1,015 t). spot_trade is capped at 500 t per action, so LOX is two trades. Expected at tick-4613 mids (LOX $140.4, LCH4 $330, LH2 $616; Tanegashima x0.95, ask x1.07, impact exp(0.00026 t)): LOX about $131k, LCH4 about $49k, LH2 about $33k, total about $213k. Stop if the total passes $245,000.",
    "actions": [{"kind": "spot_trade", "node_id": "earth_tanegashima", "commodity": "lox", "delta_tonnes": 410.5},
                {"kind": "spot_trade", "node_id": "earth_tanegashima", "commodity": "lox", "delta_tonnes": 410.0},
                {"kind": "spot_trade", "node_id": "earth_tanegashima", "commodity": "lch4", "delta_tonnes": 143.5},
                {"kind": "spot_trade", "node_id": "earth_tanegashima", "commodity": "lh2", "delta_tonnes": 52.6}]})

w("geo-5-refuel-bind.json", {
    "_readme": "RISK 2-GEO step 5. Replace <ROCKET_ASM> with the asm id from step 2 (the label may also work). Expect 'onboard now 1015.00t total (LOX 819.8, LH2 52.2, LCH4 143.0)'. booster_landing binds our starter booster program: it runs only if stage 1 keeps > 0.1 t, which this ascent does not (stage 1 is expended).",
    "actions": [{"kind": "refuel_assembly", "assembly_id": "<ROCKET_ASM>", "lox_tonnes": 819.8, "lch4_tonnes": 143.0, "lh2_tonnes": 52.2},
                {"kind": "bind_flight_software", "assembly_id": "<ROCKET_ASM>", "phase": "ascent", "program_id": "uzay_ascent_3s_v1"},
                {"kind": "bind_flight_software", "assembly_id": "<ROCKET_ASM>", "phase": "booster_landing", "program_id": "gnc-39536"}]})

w("geo-6-launch.json", {
    "_readme": "RISK 2-GEO step 6: launch to leo_return (the GEO transfer is step 7: the docs scope Earth launches to LEO/SSO, and co-38275 reached meo_ring the same way). Gates: weather 'clear' (or 'caution' with lightning_risk 0; never weather_override); geo_ring debris under 2 t; leo_return debris under 1 t (public catalog). Expect: ORBIT ACHIEVED, az=134.0, inc=51.6 (plane-change dv about 0), payload 12.9 t, fuel rem 46-51 t. Stage 1 is not recovered (expected). Stop if fuel rem is under 44 t: post the receipt before step 7.",
    "actions": [{"kind": "launch_transit", "assembly_id": "<ROCKET_ASM>", "destination_node": "leo_return", "launch_azimuth_deg": 134.0, "kits": [POD]}]})

tofs = [5.25, 5.5, 5.0, 5.75, 4.75, 6.0, 6.5, 7.0, 4.5, 8.0, 9.0, 10.0, 4.0, 12.0, 3.5]
acts = [{"kind": "bind_site_autonomy", "assembly_id": "<ROCKET_ASM>", "program_id": EDGE},
        {"kind": "launch_transit", "assembly_id": "<ROCKET_ASM>", "destination_node": "geo_ring", "tof_hours": 5.29, "transfer_mode": "hohmann", "kits": [POD]}]
acts += [{"kind": "launch_transit", "assembly_id": "<ROCKET_ASM>", "destination_node": "geo_ring", "tof_hours": t, "kits": [POD]} for t in tofs]
w("geo-7-transfer.json", {
    "_readme": ("RISK 2-GEO step 7, the tick the stage reaches leo_return. One batch: guard the stage, then up to 16 transfer attempts to geo_ring. "
                "The server prices each attempt with its own Lambert at this tick and refuses one it cannot fly (a refusal is free). The FIRST accepted attempt flies; "
                "every later one is then refused as 'in transit', which is expected and is NOT a stop signal. Ideal cost from leo_return (51.6 deg to 0.2 deg) is 4,819 m/s; "
                "the stage holds 5,289-5,356 m/s with the pod (twin). If all 16 are refused: resend the same batch next tick (the phase changes every tick), up to 20 ticks, "
                "and post the first refusal text (it should state the dv or propellant needed). If leo_return debris passes 1 t, or 20 ticks pass: stop, Claude decides "
                "(fallback: deploy the pod at leo_return)."),
    "actions": acts})

w("geo-8-arrival.json", {
    "_readme": "RISK 2-GEO step 8, the tick the stage reaches geo_ring: ONE batch, labels as ids (as on the yard flight). Then step 9.",
    "actions": [{"kind": "bind_site_autonomy", "assembly_id": "<ROCKET_ASM>", "program_id": EDGE},
                {"kind": "deploy_kit", "kit_id": POD, "label": POD_D},
                {"kind": "bind_site_autonomy", "assembly_id": POD_D, "program_id": EDGE},
                {"kind": "set_policy", "assembly_id": POD_D, "enabled": True, "duty_cycle": 1.0}]})

w("geo-9-scrap.json", {
    "_readme": "RISK 2-GEO step 9, after step 8's four receipts are ok: scrap the spent stage (Claude's rule). Note: Claude measured that a stage in orbit counts about $79k in company value and scrap counts nothing; scrapping removes a collision target next to the pod.",
    "actions": [{"kind": "scrap_assembly", "assembly_id": "<ROCKET_ASM>"}]})
print("ok")
