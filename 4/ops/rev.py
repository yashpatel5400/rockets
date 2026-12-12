import json,sqlite3,sys
c=sqlite3.connect('/home/user/rockets/4/run/stream.sqlite')
n=int(sys.argv[1]) if len(sys.argv)>1 else 20
rows=c.execute("select tick,raw from packets where type='telemetry_pulse' order by seq desc limit ?",(n+1,)).fetchall()[::-1]
def rv(r): d=json.loads(r)['data']; return d['beamed_power_revenue_usd']+d['orbital_compute_revenue_usd']
(t0,r0),(t1,r1)=rows[0],rows[-1]
print(f"ticks {t0}-{t1}: fleet revenue ${(rv(r1)-rv(r0))/(t1-t0):,.0f}/tick")
