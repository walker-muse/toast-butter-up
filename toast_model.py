import numpy as np,json,pathlib
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
rng=np.random.default_rng(20261222); N=400000; g=9.81
def sim(height,speed=0.1):
    a=rng.normal(0.05,0.005,N); eta=rng.lognormal(np.log(0.03),0.7,N); phi=np.radians(np.clip(rng.normal(70,15,N),5,85))
    omega=np.sqrt((6*g/a)*(eta/(1+3*eta**2))*np.sin(phi))
    # fast push reduces pivot spin
    omega=omega*np.exp(-speed/0.8)
    tau=np.sqrt(2*np.maximum(height-2*a,0.05)/g)
    angle=(np.degrees(phi+omega*tau)+rng.normal(0,95,N))%360
    down=((angle>90)&(angle<270)).mean()
    return float(1-down),float(np.median(np.degrees(phi+omega*tau)))
rows=[]
for h in [0.45,0.75,1.0,1.5,2.4,3.0]:
    up,ang=sim(h); rows.append({'height_m':h,'butter_up':up,'median_angle_deg':ang})
for s in [0.1,0.8,1.6,2.5]:
    up,ang=sim(0.75,s); rows.append({'speed_m_s':s,'butter_up':up,'median_angle_deg':ang})
pathlib.Path(__file__).with_name('results.json').write_text(json.dumps(rows,indent=2))
hs=[r['height_m'] for r in rows[:6]]; ups=[r['butter_up'] for r in rows[:6]]
fig,ax=plt.subplots(figsize=(7,3.4)); ax.plot(hs,ups,'o-'); ax.axhline(.5,color='gray',ls='--'); ax.set_xlabel('Table height (m)'); ax.set_ylabel('Butter up probability, model'); fig.tight_layout(); fig.savefig(pathlib.Path(__file__).parent/'figures/fig_height.pdf'); fig.savefig(pathlib.Path(__file__).parent/'figures/fig_height.png',dpi=220); plt.close(fig)
labels=['Thrown','Slid off table','Above 2.4 m','Fast flick model']
vals=[.5,.38,.53,rows[-2]['butter_up']]
fig,ax=plt.subplots(figsize=(7,3.4)); ax.barh(labels[::-1],vals[::-1]); ax.set_xlim(0,1); ax.set_xlabel('Butter up probability'); fig.tight_layout(); fig.savefig(pathlib.Path(__file__).parent/'figures/fig_compare.pdf'); fig.savefig(pathlib.Path(__file__).parent/'figures/fig_compare.png',dpi=220)
print(rows)
