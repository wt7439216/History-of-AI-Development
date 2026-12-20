from stage import *
from scipy.interpolate import PchipInterpolator
from types import SimpleNamespace as Obj
import json,bisect,datetime as dt

info=json.loads((ROOT/'sources.json').read_text('utf-8'))
beat=.53130
base=1.224
bar=4*beat
DUR=20554/60  # 342.5667 s, exact 1 full pass of BV1WNsVz9EhB

def stamp(i):
 return base+i*bar

PAUSE_BAR=74
PAUSE_END_BAR=76
PAUSE_START=stamp(PAUSE_BAR)
PAUSE_END=stamp(PAUSE_END_BAR)

def calendar(i):
 s=info[i][0]
 d=s+('-01-01' if len(s)==4 else '-01' if len(s)==7 else '')
 return dt.date.fromisoformat(d).toordinal()

def date_of(i):
 return info[i][0].replace('-','.')

# Selected publication dates only — monotonically shrinking intervals illustrating acceleration.
RECAP=[
 ('58','ChatGPT 上线'),
 ('111','AI 达到奥数金牌水平'),
 ('179','AI 推翻 80 年单位距离猜想'),
 ('rh','AI 辅助宣布黎曼猜想证明'),
 ('dozen','OpenAI 单日公开 12 篇数学手稿'),
 ('new5','Anthropic 公布 270 条生物学猜想')]

def recap_gap(i):
 return calendar(RECAP[i][0])-calendar(RECAP[i-1][0]) if i else 0

assert all(recap_gap(i)>0 for i in range(1,len(RECAP)))

HIST=[]
for row in (ROOT/'events.txt').read_text('utf8').strip().splitlines():
 if row.startswith('#'):continue
 b,k,title,short,art,one,two,note,echo,tag=row.split('|')
 HIST.append(Obj(bar=float(b),t=stamp(float(b)),date=calendar(k),k=k,title=title,short=short,art=art,
                 one=one,two=two,note=note,echo=echo.split(',') if echo else [],tag=tag))

extras=[]
for s in (ROOT/'also.txt').read_text('utf-8').splitlines():
 if not s.strip():continue
 k,desc=s.split(' ',1)
 if k!='cutoff':
  star=desc.startswith('★ ')
  extras.append(Obj(k=k,date=calendar(k),title=desc[2:] if star else desc,star=star))
extras.sort(key=lambda z:z.date)

times=[h.t for h in HIST]
days=np.array([h.date for h in HIST],dtype=float)
dates=np.array([z.date for z in extras])
seq={h.k:i for i,h in enumerate(HIST)}
steps=np.arange(len(HIST),dtype=float)

# Narrative elevation gesture (52 values for 51 events + end), never a quantitative metric.
ys=np.array([
 0.8, 3.0, 6.2, 10.0, 13.0, 12.6, 5.0, 7.6, 12.2, 6.5,
 7.8, 12.4, 14.8, 17.5, 20.5, 27.5, 32.0, 41.0, 52.0, 58.0,
 68.0, 76.0, 82.0, 90.0, 120.0, 136.0, 152.0, 168.0, 186.0, 206.0,
 228.0, 244.0, 266.0, 290.0, 314.0, 340.0, 366.0, 386.0, 408.0, 434.0,
 456.0, 482.0, 504.0, 524.0, 542.0, 578.0, 608.0, 628.0, 646.0, 672.0,
 690.0, 700.0
])
assert len(ys)==len(HIST),(len(ys),len(HIST))
hei=PchipInterpolator(steps,ys)

xgrid=np.arange(0,len(HIST)-1+.001,1/14)
datecurve=PchipInterpolator(steps,days)
ygrid=hei(xgrid);dgrid=datecurve(xgrid)
minorStep=np.interp(dates,dgrid,xgrid)

yticks=[1943,1950,1960,1970,1980,1990,2000,2010,2015,2017,2020,2022,2024,2025,2026]
tickD=np.array([dt.date(y,1,1).toordinal() for y in yticks])
extraByID={e.k:z for z,e in enumerate(extras)}

# Spread concurrent extras evenly across the interval [0.16..0.90] between main nodes so they never spill into the next era!
def crossing(x):
 i=min(len(HIST)-2,int(x));f=x-i
 t0=times[i];t1=PAUSE_START if i==23 else times[i+1]
 if f<.0001:return t0+beat*.5
 return mix(t0,t1,.16+.74*f)

extraTimes=[]
for idx_e,(x,e) in enumerate(zip(minorStep,extras)):
 raw=crossing(x)
 # Dynamic acceleration cadence: 3 beats early -> 2 beats 2023-2024 -> 1 beat 2025-2026!
 gap_beats=3 if x<24 else (2 if x<30 else 1)
 prev_t=extraTimes[-1]+beat*gap_beats if extraTimes else stamp(1)
 # Snap cleanly to beat grid and never spill across the Bar 74-76 pause
 t_cand=max(stamp(1)+beat*math.ceil((raw-base)/beat-.05),prev_t)
 if PAUSE_START-.4<t_cand<PAUSE_END:t_cand=PAUSE_END+beat
 extraTimes.append(min(t_cand,times[-1]-beat*2))

for k,e in enumerate(extras):
 e.t=extraTimes[k]
 cap_rows=2 if minorStep[k]<24 else (3 if minorStep[k]<30 else 5)
 max_life=11.0 if minorStep[k]<24 else (9.0 if minorStep[k]<30 else 7.5)
 nxt_push=extraTimes[k+cap_rows] if k+cap_rows<len(extras) else times[-1]
 e.until=min(nxt_push,e.t+max_life,times[-1])
 e.cap=cap_rows

# 9 clean, non-fragmented chapters with proper math notation (∇ instead of grad)
eras=[
 (0,'01','机器能思考吗','Σ wᵢ xᵢ  ≥  θ'),
 (6,'02','两次寒冬','∂L / ∂w'),
 (10,'03','从经验中学习','Q ( s , a )'),
 (15,'04','深度学习','f ( x )  =  W x + b'),
 (18,'05','语言与生成','softmax ( QKᵀ / √d ) V'),
 (24,'06','对话与多模态','P ( xₜ | x₁ … xₜ₋₁ )'),
 (28,'07','推理与智能体','π ( a | s )'),
 (39,'08','科学与数学前沿','∂u / ∂t  +  ( u · ∇ ) u'),
 (45,'09','时间，走到今天','ζ ( s )  =  0'),
]

# Precompute landmark burst weights (larger events get stronger rings + micro-flash)
HERO_EVENTS={0:1.25,11:1.2,15:1.45,17:1.5,18:1.55,24:1.75,29:1.35,30:1.35,32:1.55,33:1.4,35:1.3,36:1.35,38:1.45,41:1.4,45:1.7,46:1.45,49:1.45}

rng=np.random.default_rng(20261219)
dust=rng.random((540,6))
sky=rng.random((2700,4))

def moment(t):
 in_pause=(PAUSE_START<=t<PAUSE_END)
 pause_p=sat((t-PAUSE_START)/(PAUSE_END-PAUSE_START)) if in_pause else 0.
 i=max(0,min(len(HIST)-2,bisect.bisect_right(times,t)-1))
 t0=times[i];t1=PAUSE_START if i==23 else times[i+1]
 p=1. if in_pause else sat((t-t0)/max(1e-6,t1-t0))
 # 70% dwell on exact event date, 30% smooth glide to next event -> zero left/right date conflict!
 if in_pause:
  f=23.92+.08*E(pause_p)
 elif t>=times[-1]:
  f=len(HIST)-1.
 else:
  f=i+(.5-.5*cos(pi*sat((p-.70)/.30)))
 day=float(datecurve(f))
 end=ease(times[-1],times[-1]+2.25,t)
 # Horizontal compression: smooth during playback, then c_end=980 so ChatGPT sits at ~74% width!
 c_run=math.exp(float(np.interp(f,[0,6,12,15,18,24,30,36,42,46,51],
                                np.log([7500,5900,4200,2400,1450,820,460,290,210,175,155]))))
 c=mix(c_run,980.,end)
 left=mix(910.,110.,end)
 lead=mix(917.+834.*min(1.,math.log1p((day-days[0])/1900.)/1.76),1800.,end)
 ratio=(lead-left)/math.log1p(max(1.,day-days[0])/c)
 height=float(hei(f))
 hscale=mix(405./(14.+height*1.03),472./ys[-1],end)
 # Lift timeline floor slightly in 2025-2026 to give 5-row acceleration ticker spacious room
 accel_lift=ease(29.5,31.5,f)*(1.-end)
 floor=mix(712.-36.*accel_lift,790.,end)
 y=floor-height*hscale
 heat=ease(14,45,f)
 ice=(ease(5.2,6.0,f)-ease(6.75,7.25,f))+(ease(8.2,9.0,f)-ease(9.75,10.25,f))
 # Beat pulse & micro-flash on major landings
 local=t-times[i]
 w_hero=HERO_EVENTS.get(i,.85)
 flash=max(0.,(w_hero-1.15)*.16)*exp(-local*7.5) if (t>=times[0] and not in_pause and t<times[-1]) else 0.
 return Obj(t=t,i=i,p=p,f=f,day=day,end=end,c=c,x0=left,x=lead,y=y,ratio=ratio,height=height,floor=floor,
            hscale=hscale,heat=heat,ice=ice,in_pause=in_pause,pause_p=pause_p,accel_lift=accel_lift,flash=flash,
            col=tint(tint(C,A,heat*.62),B,ice),h=HIST[i],local=local,beat=exp(-6.5*((t-base)%beat)))

def ordinate(s,y):
 # Gentle q during run and clean q=2.35 at end so 2022->2026 sweeps smoothly skyward!
 q_run=1.+1.35*ease(16,38,s.f)+.55*ease(38,51,s.f)
 q=mix(q_run,2.35,s.end)
 return s.floor-s.hscale*(.08*y+.92*s.height*(y/max(1e-6,s.height))**q)

def shapes(s,days0,y):
 return (s.x-s.ratio*np.log1p(np.maximum(s.day-days0,0)/s.c),ordinate(s,y))

def map_date(s,date,y):
 return s.x-s.ratio*math.log1p(max(s.day-date,0)/s.c),ordinate(s,y)

def air(g,s):
 t=s.t;heat=s.heat;c=s.col
 for a,b,w,d,f,r in dust.tolist():
  dist=1920+300;speed=16+56*w+heat*heat*230
  x=(dist*a-t*(7+23*w)-heat**3*(120+380*w))%dist-140
  y=(b*1180+sin(f*23+t*.26)*20+t*(.5+r*5))%1180-50
  bright=(.18+.26*f)*(.65+.35*sin(t*.94+76*d))*(.54+.46*w)
  if x<849 and 180<y<950 and s.end<.5 and not s.in_pause:bright*=.45
  if s.ice>.05:y=(y+t*36*r*s.ice)%1180-45
  rr=(.5+w**4*1.6)*(1+s.ice*.55)
  if f<.055:g.glow(x,y,rr*8,c,bright*.8)
  # Enhanced speed lines after ChatGPT!
  if s.f>=24 and w>.58 and x>850 and t<times[-1] and not s.in_pause:
   spd=ease(24,42,s.f)
   g.line(x,y,x+(24+165*spd)*w,y,c,bright*(.25+.28*spd),rr*.58)
  g.dot(x,y,rr,c if r>.5 else S,bright)

def cover_art(g,t=0.,poster=False):
 """Dual-aspect (16:9 & 4:3 center-crop safe) exponential curve cover = Video Frame 0!
 All critical text, curve landmarks, beacon, and brackets sit inside x in [285, 1635]
 (4:3 center crop = [240, 1680]) and above y = 955 (clear of Bilibili duration badge).
 """
 # Evaluate final overview geometry mapped cleanly into the 4:3-safe horizontal core [292, 1618]
 s_end=moment(times[-1]+4.0)
 collapse=0. if poster else ease(times[0]-.58,times[0]+.02,t)
 zoom=1. if poster else (1.+.042*ease(0.,times[0]-.55,t)+.14*collapse)
 # Smooth organic glow pulse on beats (no discontinuous 1-frame snap!)
 ph_b=((t-base)%beat)/beat
 beat_p=0. if poster else (sin(pi*sat(ph_b/.14)) if ph_b<.14 else exp(-5.5*(ph_b-.14)))*ease(0.,.30,t)
 a_all=1.-collapse
 if a_all<=.001:return
 g.alpha=a_all

 def Zp(x,y):return (960.+(x-960.)*zoom,540.+(y-540.)*zoom)

 # Curve geometry: left=292, lead=1618 (width=1326, c=920 puts ChatGPT at ~72% -> x=1252)
 c_cov=920.
 left_c=292.;lead_c=1618.;floor_c=774.;hscale_c=458./ys[-1]
 ratio_c=(lead_c-left_c)/math.log1p(max(1.,days[-1]-days[0])/c_cov)
 def cmap(d_arr,y_arr):
  xs=lead_c-ratio_c*np.log1p(np.maximum(days[-1]-d_arr,0.)/c_cov)
  ys_out=floor_c-hscale_c*(.08*y_arr+.92*ys[-1]*(y_arr/ys[-1])**2.35)
  return xs,ys_out

 # Subtle widescreen horizon extension into 16:9 wings so 16:9 feels seamlessly full-bleed
 g.line(*Zp(70.,floor_c+38),*Zp(1850.,floor_c+38),S,.14,1.)
 g.line(*Zp(left_c,floor_c+38),*Zp(lead_c,floor_c+38),S,.32,1.2)

 X,Y=cmap(dgrid,ygrid)
 stroke=[Zp(u,v) for u,v in zip(X.tolist(),Y.tolist())]
 g.path(stroke,C,.055,22)
 g.path(stroke,C,.24,8)
 g.path(stroke,C,.98,3.4,7)
 g.path(stroke,I,.98,1.4)

 # Subtle persistent lineage web inside the 4:3-safe core
 XN,YN=cmap(days,ys)
 loc=[Zp(u,v) for u,v in zip(XN.tolist(),YN.tolist())]
 for idx_h,h in enumerate(HIST[:-1]):
  x2,y2=loc[idx_h]
  for e in h.echo:
   if e in seq:
    x1,y1=loc[seq[e]]
    hh=min(108.,(x2-x1)*.28)
    pts=[(mix(x1,x2,v/20),mix(y1,y2,v/20)-hh*sin(pi*v/20)) for v in range(21)]
    g.path(pts,C,.052,1.0)

 for i in range(len(HIST)):
  x,y=loc[i]
  g.dot(x,y,3.5 if i in (0,2,11,15,17,18,24,32,33,45,51) else 2.1,I if i!=24 else C,.88)

 # Blazing beacon at 2026.12.19 (x=1618 -> 62px safely inside 4:3 right edge 1680!)
 tx,ty=loc[-1]
 g.flare(tx,ty,9.2+3.*beat_p,C,1.)
 g.glow(tx,ty,245.+36.*beat_p,C,.32)

 # Clean landmark callouts along the flat 72% span (all inside [292, 1252], zero crowding!)
 cover_tags=[
  (0,18,74),(2,0,142),(6,0,74),(8,0,140),(11,0,74),
  (15,0,78),(17,0,144),(18,0,210),(24,-22,90)
 ]
 for idx,off,hh in cover_tags:
  x,y=loc[idx]
  g.line(x,y,x,y-hh+20,C,.38,1.2)
  g.center(HIST[idx].short,x+off,y-hh,21,C if idx==24 else I,.90,'m',132)
  g.center(info[HIST[idx].k][0][:4],x+off,y-hh-28,18,C,.82,'d')

 # Right steep-curve milestones (all cleanly inside x < 1618, well separated from ChatGPT!)
 for n,(idx,lbl) in enumerate([(33,'2025 奥数金牌'),(39,'2026.05 单位距离'),(45,'11.20 黎曼猜想'),(49,'12.17 270 生物猜想')]):
  x,y=loc[idx]
  yy=610-n*88
  g.path([(x-9,y),(x-34,yy),(x-50,yy)],C,.62,1.4)
  g.txt(lbl,x-58,yy,21,C if n>=2 else I,.94,'m',1)

 # Bottom brackets: 72% left (约 79 年) vs 28% right (1,480 天), y=924 safely ABOVE Bilibili duration badge!
 x_cg,_=loc[24]
 x_l,y_ax=Zp(left_c,floor_c+38)
 x_r,_=Zp(lead_c,floor_c+38)
 h_br=y_ax+52
 g.path([(x_l,h_br-11),(x_l,h_br),(x_cg-8,h_br),(x_cg-8,h_br-11)],S,.58,1.5)
 g.center('1943  →  ChatGPT ： 约 79 年',(x_l+x_cg-8)*.5,h_br+40,28,I,.94,'s')
 g.path([(x_cg+8,h_br-11),(x_cg+8,h_br),(x_r,h_br),(x_r,h_br-11)],C,.90,2.0)
 g.center('ChatGPT  →  今天 ： 1,480 天',(x_cg+8+x_r)*.5,h_br+40,27,C,1.,'s')

 # Hero title block: rock-steady typography (zero text jitter!), light halo breathes smoothly with beat!
 g.txt('2026.12.19',1626,104,70,I,.96,'t',1)
 g.glow(720,214,420+28*beat_p,A,.13+.05*beat_p,88)
 g.txt('79 年  vs  1,480 天',288,214,108,C,1.,'h')
 g.txt('一条线看完 AI 发展史',292,334,60,I,.98,'s')
 g.line(292,398,840,398,C,.58,1.6)
 g.txt('1943 — 2026.12.19   ·   时间，开始加速了',292,442,27,tint(I,C,.45),.92,'m')

 # Transition flash right onto 1943 origin at Bar 1
 if collapse>.01:
  g.alpha=1.
  fx,fy=mix(tx,917.,collapse),mix(ty,712.,collapse)
  g.flare(fx,fy,12.+22.*sin(pi*collapse),I,sin(pi*collapse))
  g.rect(-2,-2,1924,1084,I,.28*sin(pi*collapse)**2)
 g.alpha=1.

def accel_interlude(g,s):
 """Bar 74 -> Bar 76 (4.25 s): Full-frame dramatic pause + countdown right inside the BGM valley!"""
 p=s.pause_p
 a=ease(0.,.14,p)*(1.-ease(.88,1.,p))
 # Dim canvas slightly so center statement owns the screen
 g.rect(-2,-2,1924,1084,D,.68*ease(0.,.18,p)*(1.-ease(.90,1.,p)))
 g.alpha=a
 # Remaining days countdown to ChatGPT (15 -> 0)
 rem=max(0,round(15*(1.-ease(.08,.86,p))))
 g.center('距离 ChatGPT 上线',960,342,32,S,.85,'m')
 g.glow(960,446,340,C,.18,120)
 g.center(f'还有  {rem}  天' if rem>0 else '就是今天',960,446,96,C,1.,'s',scale=1.+.06*exp(-8.*((p*8)%1)))
 g.line(640,536,1280,536,C,.48*ease(.18,.45,p),1.5)
 # Signature thesis line
 a_txt=ease(.26,.54,p)
 g.center('时间，开始加速了。',960,626+14*(1.-a_txt),82,I,a_txt,'h')
 a_sub=ease(.48,.74,p)
 g.center('接下来，时间刻度将从「年」变成「月」，再变成「日」',960,718,30,tint(S,C,.45),a_sub,'m')
 # Pre-impact bright charge right before Bar 76 ChatGPT explosion
 charge=ease(.82,1.,p)
 if charge>0:
  g.alpha=1.
  g.flare(s.x,s.y,8.+24.*charge,C,charge)
  g.rect(-2,-2,1924,1084,I,.32*charge*charge)
 g.alpha=1.

def clock(g,s,a):
 day=dt.date.fromordinal(round(s.day))
 end=s.end
 # Unit switches cleanly at ChatGPT (#24 -> 月) and METR (#35 -> 日)
 if s.f<24:
  sz=145;lab=str(day.year);unit='年'
 elif s.f<35:
  sz=116;lab=f'{day.year}.{day.month:02}';unit='月'
 else:
  sz=96;lab=day.strftime('%Y.%m.%d');unit='日'
 if s.f>=len(HIST)-1:lab='2026.12.19'
 x=1815;y=133
 g.alpha=a*(1.-end)
 g.glow(1657,y,401,s.col,.087,132)
 g.numbers(lab,x,y,sz,tint(I,s.col,.23),1,1)
 g.txt('时间刻度   /   '+unit,x-4,238,23,s.col,.88,'m',1)

 # Unit-switch glowing banner cleanly left of "时间刻度 / 月|日" (never collides with high curve tip!)
 if s.i==24 and s.local<3.2:
  ua=ease(0.,.25,s.local)*(1.-ease(2.4,3.2,s.local))
  g.pill('进入「月」刻度',1468,238,19,C,ua,True)
 elif s.i==35 and s.local<3.2:
  ua=ease(0.,.25,s.local)*(1.-ease(2.4,3.2,s.local))
  g.pill('进入「日」刻度',1468,238,19,C,ua,True)

 # Pre-ChatGPT countdown from Transformer (#18) through Stable Diffusion (#23)!
 if 18<=s.i<=23 and not s.in_pause:
  rem=max(0,calendar('58')-round(s.day))
  ca=ease(0.,.6,s.t-times[18])*(1.-ease(PAUSE_START-.4,PAUSE_START,s.t))
  g.txt(f'距 ChatGPT 上线  ·  还有 {rem:,} 天',x-4,282,22,tint(C,I,.35),.86*ca,'m',1)
 g.alpha=1.

def burst(g,x,y,age,c,weight=1.):
 if age<0 or age>2.1:return
 z=age/2.1;wave=(1.-(1.-z)**3)*weight
 g.ring(x,y,142*wave,c,.58*(1.-z)**3,1.7)
 g.ring(x,y,78*wave,c,.40*(1.-z)**3,2.2)
 if weight>1.35:
  g.ring(x,y,210*wave,I,.25*(1.-z)**3,1.2)
 for n,(j,k,m,r) in enumerate(sky[:min(160,int(92*weight))].tolist()):
  ax=x+cos(tau*j)*k**.6*wave*205;ay=y+sin(tau*j)*k**.6*wave*160+42*z*z
  g.fire(ax,ay,(1.3+2*m)*(1.-z),c,(1.-z)**1.8*(.36+r*.42)*ease(0,.19,age))

def timeline(g,s,a):
 t=s.t;end=s.end
 g.alpha=a
 k=bisect.bisect_right(xgrid,s.f)
 X,Y=shapes(s,dgrid[:k],ygrid[:k])
 stroke=list(zip(X.tolist(),Y.tolist()))+[(s.x,s.y)]
 left=s.x0;top=s.floor
 g.line(left,top+41,mix(1812,1800,end),top+41,S,.28,1)

 # Clean non-ghostly date ticks (binary threshold >= 82px clearance so ticks never look half-broken!)
 last=-1e6
 for v,d in zip(yticks,tickD):
  if d>s.day:break
  x=map_date(s,d,0)[0]
  if x<left+14:continue
  op=sat((x-last-78)/10)*sat((s.x-x-28)/26)
  if op>.45:
   g.line(x,top+35,x,top+48,S,.62*op,1)
   g.center(v,x,top+72,23,S,.86*op,'d')
   last=x

 XN,YN=shapes(s,days,ys);XM,YM=shapes(s,dates,hei(minorStep))
 loc=list(zip(XN.tolist(),YN.tolist()))

 # Persistent faint historical lineage web (real verified ancestor edges!)
 max_hist=min(len(HIST)-1,s.i)
 for idx_h in range(max_hist+1):
  x2,y2=loc[idx_h]
  for e in HIST[idx_h].echo:
   if e in seq:x1,y1=loc[seq[e]]
   elif e in extraByID:x1,y1=XM[extraByID[e]],YM[extraByID[e]]
   else:continue
   if x1<left-40 or x2-x1<12:continue
   hh=min(155.,(x2-x1)*.38,max(36.,(y2+y1)*.5-285.))
   pts=[(mix(x1,x2,v/28),mix(y1,y2,v/28)-hh*sin(pi*v/28)) for v in range(29)]
   web_a=.065+.045*end
   g.path(pts,C if end>.3 else s.col,web_a,1.0)

 # Active echo pulse with travelling light particles for current event
 if not s.in_pause and not end:
  for e in s.h.echo:
   if e in seq:x,y=loc[seq[e]]
   elif e in extraByID:x,y=XM[extraByID[e]],YM[extraByID[e]]
   else:continue
   phase=s.local/2.8
   if phase<0 or phase>1:continue
   b=sin(pi*phase)**.65
   hh=min(183.,(s.x-x)*.44,max(48.,(s.y+y)*.5-289.))
   pts=[(mix(x,s.x,v/64),mix(y,s.y,v/64)-hh*sin(pi*v/64)) for v in range(65)]
   g.path(pts,s.col,b*.36,1.6)
   g.ring(x,y,12+11*b,s.col,b*.72)
   for j in range(14):
    q=sat(E(phase*1.65)-j*.011)
    g.dot(*pathpoint(pts,q),3.5-j*.14,C,b*(1-j*.065))
   g.fire(*pathpoint(pts,E(phase*1.65)),4.4,s.col,b)

 # Core glowing timeline curve
 g.path(stroke,s.col,.045,19)
 g.path(stroke,s.col,.22,7)
 g.path(stroke,s.col,.98,3.2,6)
 g.path(stroke,I,.98,1.35)

 for i in range(len(dates)):
  if dates[i]>s.day:break
  g.dot(XM[i],YM[i],2.45,C if extras[i].star else I,.90)
 for i in range(min(len(HIST),int(s.f)+1)):
  x,y=loc[i]
  g.fire(x,y,4.4 if i in HERO_EVENTS else 3.0,C,.94)

 if end<.999 and not s.in_pause:
  g.alpha=a*(1.-end)
  chosen=[]
  ordered=[s.i]+[45,46,24,18,17,15,32,33,38,39,41,11,8,6,0,30,36,49,3,21,29,28,26,9,2,4,5,10,12,13,14,16,19,20,22,23,25,27,31,34,35,37,40,42,43,44,47,48,50]
  for i in dict.fromkeys(ordered):
   if i>s.i or i>=len(HIST)-1:continue
   x,y=loc[i];last=(i==s.i)
   label=HIST[i].short
   fs=31 if last else 22
   w=g.label(label,fs,'m')[0]
   px=min(1814-w/2,max(875+w/2,x+(.5*w+12 if last and x<1040 else 0)))
   above=(i in (0,2,3,5,8,15,17,18,24,29,32,33,38,39,41,45) and not last)
   py=y-(40 if above else -42)
   if last and py>top+20:py=y-49
   if not last and py>top+18:py=y-44
   if py<295:py=y+43
   if last and i in (5,8):py=y-48
   # Fix LeNet-5 (#12) and all subsequent active labels cleanly to the left of the rising slope!
   if last and i>=12:
    px=x-w/2-48;py=y-22
   if last and i==0:px=x+48
   if py>top+26:continue
   # Crisp clearance check: reject labels below 0.55 so we NEVER show ghostly colliding text!
   alpha=1.
   for bx,by,bw in chosen:
    gap=max(abs(px-bx)-(w+bw)*.5,abs(py-by)-26)
    alpha=min(alpha,sat((gap-8)/14))
   if not last:
    alpha*=sat((math.hypot(x-s.x,y-s.y)-82)/90)
    for j in range(len(stroke)-1,-1,-4):
     ax,ay=stroke[j]
     if ax<px-w*.5-16:break
     if abs(ax-px)<w*.5+9:alpha=min(alpha,sat((abs(ay-py)-16)/14))
   if alpha<.55 and not last:continue
   chosen.append((px,py,w))
   if last:alpha*=ease(0,.42,s.local)
   if last and i>=12:g.line(x-6,y-2,x-40,py+3,s.col,alpha*.78,1.3)
   else:g.line(x,y,x,py+(-1 if py>y else 1)*19,s.col,alpha*.42,1.)
   g.center(label,px,py,fs,s.col if last else I,alpha*(1. if last else .80),'m')
  g.alpha=a

 if s.t<times[-1] and not s.in_pause:
  burst(g,*loc[s.i],s.local,s.col,HERO_EVENTS.get(s.i,.84))
 elif t>=times[-1] and t<times[-1]+2.2:
  burst(g,s.x,s.y,t-times[-1],C,1.55)

 g.flare(s.x,s.y,7.2+2.6*s.beat,s.col,1.)
 g.glow(s.x,s.y,165,s.col,.38)
 g.alpha=1.

def foot(g,s,a):
 """Dynamic accelerating concurrent-event ticker: 2 rows early -> 3 rows 2023-24 -> 5 rows 2025-26!"""
 if a<.001 or s.in_pause:return
 g.alpha=a
 t=s.t
 ix=bisect.bisect_right(extraTimes,t)
 # Smooth divider & row pitch based on acceleration era
 lift=s.accel_lift
 div_y=mix(844.,790.,lift)
 row_h=mix(58.,45.,lift)
 fs=round(mix(27.,22.,lift))
 max_show=5 if lift>.4 else (3 if s.f>=24 else 2)

 g.line(911,div_y,1812,div_y,S,.21,1.)
 if lift>.5:
  g.txt('同期进展 · 加速流',1812,div_y-16,17,C,.58,'m',1)

 shown=[]
 for k in range(max(0,ix-max_show-1),ix):
  h=extras[k];age=t-h.t
  if age<0 or t>h.until+.45:continue
  shown.append((k,h,age))

 # Most recent at top, older gliding smoothly downward!
 for pos_idx,(k,h,age) in enumerate(reversed(shown)):
  if pos_idx>=max_show+1:continue
  first=E(age/.30)
  out=E((t-h.until)/.35)
  # Smooth slot index accounting for newly entering items above
  shift=0.
  for m in range(k+1,ix):
   if t<=extras[m].until+.45:
    shift+=E((t-extras[m].t)/.30)
  y=div_y+36+shift*row_h-10*(1.-first)
  if y>1062:continue
  fade_slot=1.-sat((shift-(max_show-1))/1.0)
  alpha=first*(1.-out)*fade_slot*(.96 if pos_idx==0 else max(.52,.88-.09*pos_idx))
  if alpha<=.02:continue
  col_d=C if h.star else s.col
  col_t=C if h.star else I
  g.dot(920,y,3.5 if h.star else 2.6,col_d,alpha)
  if h.star:g.glow(920,y,18,C,alpha*.55)
  g.txt(date_of(h.k),942,y,fs,col_d,alpha,'d')
  x_txt=1092 if fs<=23 else 1114
  g.txt(('★ ' if h.star else '')+h.title,x_txt,y,fs,col_t,alpha,'m',maxw=1812-x_txt)

 if not ix:
  g.txt('从一个开关，到一场对话。',913,div_y+46,30,C,.84,'s')
 g.alpha=1.
