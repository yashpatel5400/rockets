import sys, math
sys.path.insert(0,''+__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/../../../swarm-rocket/src')
from swarm_rocket.spacerace import rk4_twin as tw
MEO3 = dict(name='meo3', bus_dry_mass_t=4.076, fairing=dict(diameter_m=5.4, length_m=14.0, mass_t=2.0353846, max_q_pa=54000.0), stages=[
    dict(name='S1', propellant='methalox', propellant_mass_t=650.0, engine_count=16, thrust_per_engine_kn=1200.0, nozzle_expansion_ratio=18.0, reusable=True, dry_mass_t=52.88565217),
    dict(name='S2', propellant='hydrolox', propellant_mass_t=300.0, engine_count=4, thrust_per_engine_kn=900.0, nozzle_expansion_ratio=85.0, reusable=False, dry_mass_t=26.38843478),
    dict(name='S3', propellant='hydrolox', propellant_mass_t=65.0, engine_count=1, thrust_per_engine_kn=360.0, nozzle_expansion_ratio=100.0, reusable=False, dry_mass_t=6.00604348)])
asc=open(''+__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/../shared-for-folder-2/ascent_3stage_tauceti.py').read()
boo=open(''+__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/../shared-for-folder-2/uav_booster.py').read()
def fly(lat,az,payload,wind=7.0,seed=None,booster=None):
    return tw.simulate_flight_rk4(asc, MEO3, phase='ascent', body_id='earth', lat_deg=lat, elevation_m=35.0, launch_azimuth_deg=az, payload_mass_t=payload, wind_shear_ms=wind, dispersion_seed=seed, booster_source=booster, record_trace=False, max_time_s=1500.0, target_alt_m=400000.0)
for tag,lat,az,p in (('omelek check 9t az90 (stand: 157.5x189.9, 57.5 t left)',9.048,90.0,9.0),('tanegashima 12.6t az134',30.4,134.0,12.6),('tanegashima 25.2t az134',30.4,134.0,25.2)):
    r=fly(lat,az,p,booster=boo)
    left=r.remaining_fuel_t; mf=6.006+4.076+p
    dv=469.2*9.80665*math.log((mf+left)/mf) if r.success else 0
    b=r.booster_result
    print(tag,'| ok',r.success,r.outcome,'%.0fx%.0f km'%(r.periapsis_m/1000,r.apoapsis_m/1000),'maxQ %.1f g %.1f'%(r.max_q_pa/1000,r.max_g_load),'left %.1f t'%left,'stage',r.stage_idx,'dv avail %.0f m/s'%dv,'booster',(b.outcome if b else None),'err',r.error)
