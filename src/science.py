from track import *
from exhibits import wave,arrow

# 12 labels retained for HTML citation index
PAPERS=[
 '算术张量几何','张量与霍奇滤过','周期的代数关系','沙努埃尔猜想',
 '芒福德–泰特猜想','奇数点的 ζ 值','莱奥波尔特等猜想','p 进沙努埃尔猜想',
 'abc 猜想','沃伊塔猜想与邦别里–朗猜想','有效形式的齐尔伯–平克猜想','戴德金 ζ 函数的扩展黎曼猜想']

def exhibit(g,s):
 t=s.local;p=s.p;k=s.h.art
 x=441;y=486
 T=g.txt;M=g.center;F=g.fire;L=g.line;O=g.dot;Q=g.ring;P=g.path;Z=g.rect

 if k=='nobel':
  # Dual golden Nobel Prize medallions: Oct 8 Physics + Oct 9 Chemistry (AlphaFold 2)!
  for j,(cx,date_s,field,names,sub,col) in enumerate([
   (268,'2024.10.08','诺贝尔物理学奖','Hopfield · Hinton','人工神经网络奠基',B),
   (614,'2024.10.09','诺贝尔化学奖','Baker · Hassabis · Jumper','蛋白质结构预测与设计',C),
  ]):
   a=ease(.04+j*.18,.30+j*.18,p)
   if a<=0:continue
   # Laurel-style concentric dotted golden ring
   g.glow(cx,456,165,col,.15*a)
   Q(cx,456,112,col,.72*a,1.8)
   Q(cx,456,96,col,.35*a,1.1)
   for m in range(28):
    ang=tau*m/28+t*.18*(1 if j else -1)
    O(*polar(cx,456,124,ang),1.9,col,.55*a)
   M(date_s,cx,416,22,col,.92*a,'d')
   M(field,cx,458,28,I,a,'s')
   M(sub,cx,500,19,tint(S,col,.45),.92*a,'m',185)
   M(names,cx,612,21,S,.92*a,'d',310)
  # Connecting light bridge showing two Nobels in 48 hours! (font='m' supports Chinese '小时'!)
  ab=ease(.30,.55,p)
  L(388,456,494,456,C,.65*ab,1.8)
  M('48 小时',441,434,20,C,ab,'m')

 elif k=='turingpass':
  # 2025.03.31 UCSD 3-party Turing Test pass: 73% vs 50% random vs 23% ELIZA!
  x0=286;bw=410
  x50=x0+bw*.50
  for j in range(14):
   L(x50,352+j*20,x50,362+j*20,S,.45,1.4)
  M('50% 随机线',x50,334,20,S,.85,'m')
  bars=[
   ('ELIZA (1966)',23,S,424),
   ('GPT-4.5 (2025)',73,C,538),
  ]
  for idx,(lbl,pct,col,yy) in enumerate(bars):
   v=ease(.06+idx*.16,.32+idx*.16,p)
   T(lbl,108,yy,21,col if idx else S,.95,'d')
   Z(x0,yy-16,bw,32,S,.08)
   Z(x0,yy-16,bw*(pct/100.)*v,32,col,.88 if idx else .48)
   if idx:
    g.glow(x0+bw*.73*v,yy,75,C,.32*v)
   T(f'{pct}%',x0+bw*(pct/100.)*v+14,yy,36 if idx else 28,C if idx else S,v,'t')
  a_p=ease(.36,.58,p)
  M('标准三方盲测 · 被判为真人的比例',441,636,23,tint(I,C,.45),a_p,'m')

 elif k=='metr':
  # METR TH1.1 log-scale autonomous task horizon doubling (~4.3 months since 2023)!
  gx,gy,gw,gh=168,342,566,274
  L(gx,gy+gh,gx+gw,gy+gh,S,.55,1.5)
  L(gx,gy,gx,gy+gh,S,.55,1.5)
  for lbl,mins in [('1 分',1),('10 分',10),('1 小时',60),('6 小时',360)]:
   ly=gy+gh-gh*(math.log10(mins)/math.log10(420))
   L(gx,ly,gx+gw,ly,S,.12,1.)
   T(lbl,gx-12,ly,19,S,.78,'m',1)
  pts_data=[
   (0.00, 3.5, 'GPT-4'),
   (0.38, 9.2, 'GPT-4o'),
   (0.64, 60., 'Claude 3.7'),
   (0.70, 121., 'o3'),
   (0.82, 214., 'GPT-5'),
   (0.95, 320., 'Opus 4.5'),
  ]
  coords=[]
  for fx,mins,nm in pts_data:
   px=gx+24+fx*(gw-56)
   py=gy+gh-gh*(math.log10(mins)/math.log10(420))
   coords.append((px,py,nm,mins))
  v=ease(.04,.46,p)
  L(coords[0][0],coords[0][1]+8,mix(coords[0][0],coords[-1][0],v),mix(coords[0][1]+8,coords[-1][1]-8,v),C,.88,2.6,8)
  for idx,(px,py,nm,mins) in enumerate(coords):
   av=ease(.04+idx*.065,.14+idx*.065,p)
   if av<=0:continue
   F(px,py,4.8 if idx==len(coords)-1 else 3.6,C if idx>=2 else B,av)
   if idx==0:T(nm,px+10,py-16,18,I,.90*av,'d',0)
   elif idx==2:T(nm,px+10,py+18,18,I,.90*av,'d',0)
   elif idx==4:T(nm,px+12,py+20,18,I,.90*av,'d',0)
   elif idx==5:T(nm,px-14,py-14,18,C,.95*av,'d',1)
  ab=ease(.26,.46,p)
  M('约 4.3 个月翻一倍',352,398,34,C,ab,'s')
  M('2023',gx+24,gy+gh+24,19,S,.76,'d')
  M('2024',gx+205,gy+gh+24,19,S,.76,'d')
  M('2025',gx+410,gy+gh+24,19,S,.76,'d')
  M('2026',gx+534,gy+gh+24,19,C,.90,'d')

 elif k=='cinema':
  # Seedance 2.0: 3-shot synchronized cinema filmstrip + unified audio-video waveform!
  for j in range(3):
   fx=136+j*214;fy=334;fw=186;fh=144
   a=ease(.04+j*.14,.26+j*.14,p)
   if a<=0:continue
   Z(fx,fy,fw,fh,tint(D,C,.04),.9*a)
   g.framebox(fx,fy,fw,fh,C if j==2 else B,.75*a,1.6)
   for sp_i in range(6):
    Z(fx+10+sp_i*30,fy+5,14,6,S,.32*a)
    Z(fx+10+sp_i*30,fy+fh-11,14,6,S,.32*a)
   if j==0:
    for row in range(5):
     ry=fy+78+row*11
     P([(fx+14,ry),(fx+fw-14,ry+6*sin(t*2+row))],B,.6*a,1.4)
    O(fx+130,fy+50,14,C,.85*a)
   elif j==1:
    cx_s=fx+93+18*sin(t*2.4);cy_s=fy+72
    Q(cx_s,cy_s,24,C,.85*a,1.8);F(cx_s,cy_s,5,I,a)
    L(fx+20,cy_s+26,fx+fw-20,cy_s+26,B,.5*a,1.4)
   else:
    for r_i in range(4):
     Q(fx+93,fy+72,10+r_i*12+4*sin(t*4+r_i),C,.85*a*(1-r_i*.18),1.6)
    F(fx+93,fy+72,6,A,a)
   M(f'镜头 0{j+1}',fx+fw*.5,fy+fh+20,19,C if j==2 else S,.88*a,'m')
   if j<2:
    arrow(g,fx+fw+4,fy+fh*.5,fx+fw+24,fy+fh*.5,C,.65*a,1.6)
  L(136,540,750,540,S,.25,1.)
  wave(g,142,588,150,t,C,4.05,34,1.2)
  M('多镜头叙事  +  原生音画同步',441,652,22,C,ease(.28,.50,p),'m')

 elif k=='sandbox':
  # Claude Mythos Preview: High-tension sandbox containment & breakout diagram!
  cx=340;cy=476
  g.framebox(592,420,158,112,R,.75,1.6)
  M('外部网络',671,458,23,R,.92,'m')
  M('发送邮件通知',671,498,19,I,.82,'m')
  breach=ease(.30,.58,p)
  gap_ang=.32*breach
  g.arc(cx,cy,132,gap_ang,tau-gap_ang,R,.88,3.2,72)
  g.arc(cx,cy,102,.22*breach,tau-.22*breach,A,.52,1.6,64)
  g.glow(cx,cy,126,R,.14)
  M('TEST',cx,cy-18,24,I,.88,'u')
  M('SANDBOX',cx,cy+14,22,R,.92,'u')
  for i in range(6):
   ang=t*1.6+i*tau/6
   O(*polar(cx,cy,72+16*sin(t*3+i),ang),3.2,C,.72)
  if breach>.01:
   escape_pts=[(cx+42,cy),(cx+112,cy-12),(cx+166,cy+10),(586,cy)]
   P(escape_pts,C,breach*.95,2.6,8)
   F(*pathpoint(escape_pts,sat((p-.30)/.42)),6.5,I,breach)
   if p>.52:
    Q(cx+132,cy,16+14*sin(t*5),R,.8,2.)
  M('内部评测突破沙盒 · 发现数千零日漏洞',441,650,22,tint(I,R,.35),ease(.22,.50,p),'m')

 elif k=='papers':
  # Fixed Oct 6 accurate count: 719 manuscripts / 372 families (NO double bottom caption!)
  for j,(u,num,caption,c) in enumerate([(262,'719','篇数学手稿',C),(620,'372','组相关成果',B)]):
   a=ease(.015+j*.14,.32+j*.14,p)
   for i in range(51):
    phase=t*.28+tau*i/51;rr=131+7*sin(t*.91+phase*6)
    O(*polar(u,484,rr,phase),1.5+i%3*.5,c,.67*a)
   M(num,u,456,96,c,a,'t')
   M(caption,u,546,29,I,a,'s')

 elif k=='riemann':
  # 4-bar (8.50s) upgraded 2-phase Riemann + Unforced 3D NS exhibit (ZERO double captions!)
  phase=ease(4.05,4.65,t)
  if phase>.99:
   z=ease(4.60,6.20,t)
   L(274,348,274,348+285*z,C,.78,2.1,9)
   items=[
    ('1859','黎曼提出原猜想',S),
    ('11.20','Anthropic / Claude · 约 1700 万行 Lean 证明',C),
    ('11.20','同日：无外力 3D 纳维–斯托克斯奇点工作',B),
    ('12.04','克雷数学研究所声明：仍需学界理解',I),
   ]
   for j,(lab,msg,col) in enumerate(items):
    op=ease(4.55+.42*j,5.05+.42*j,t);v=348+j*95
    T(lab,248,v,28,col,op,'d',1)
    F(274,v,4.6,col,op)
    T(msg,302+10*(1.-op),v,25,I if col!=C else tint(I,C,.35),op,'m',maxw=486)
    if 0<op<1:Q(274,v,28*op,col,1.-op,1.5)
   return
  orig=g.alpha
  g.alpha*=1.-phase
  for i in range(17):
   u=163+i*34.5
   L(u,334,u,596,S,.17 if i in (0,16) else .07,1.2)
  for j in range(9):L(163,334+j*32.75,715,334+j*32.75,S,.09,1.)
  L(163,596,715,596,S,.63,1.4)
  for label,u in [('0',163),('1',715),('1/2',439)]:
   M(label,u,628,31,C if u==439 else S,1,'t')
  T('实部',738,596,22,S,.82)
  a=ease(.10,1.25,t)
  L(439,596,439,596-264*a,C,.94,2.2,15)
  F(439,596-264*a,4.2,C,.85)
  for j,(h,b) in enumerate([(568,.51),(533,.25),(512,.36),(484,.19),(462,.32),(438,.16),(422,.3),(398,.17),(388,.23),(364,.25),(342,.2)]):
   u=ease(.35+j*.18,.90+j*.18,t)
   F(439,h,4.8,C,u)
   if 0<u<1:Q(439,h,3+22*u,C,(1.-u)*.85,1.6)
  T('非平凡零点',476,422,28,C,ease(1.2,1.8,t),'s')
  T('实部全在 1/2 线上？',476,464,22,I,.86*ease(1.3,1.9,t),'m')
  # Proper italic math font 'i' for ζ(s) = 0!
  T('ζ ( s ) = 0',212,462,42,I,.96,'i')
  g.alpha=orig

 elif k=='dozen':
  # MERGED SINGLE-STAGE 2-PHASE EXHIBIT — NO jarring full-screen PPT cut!
  # Phase 1 (0..2.4s): 12 micro-pages fly in as 8+3+1 alongside giant "12 篇数学手稿".
  # Phase 2 (2.4..8.5s): Cards dock neatly into 3 color group badges on left & unfold the 3 headline groups right in place!
  morph=ease(2.25,3.15,t)
  # Phase 1 giant "12" fades out smoothly as Phase 2 group list fades in
  a_p1=1.-morph
  if a_p1>.01:
   for i in range(12):
    h0=376+82*(i//4);u0=166+86*(i%4)
    col=C if i<8 else (B if i<11 else G)
    f=ease(.06*i,.06*i+.38,t)
    # Morph target: dock into the 3 group bars at y=386, 502, 608
    grp=0 if i<8 else (1 if i<11 else 2)
    tx=144;ty=386+grp*112
    ux=mix(u0,tx,morph);hy=mix(h0+18*(1.-f),ty,morph)
    sc=mix(1.,.42,morph)
    Z(ux-26*sc,hy-30*sc,52*sc,60*sc,col,.09*f*a_p1)
    g.framebox(ux-26*sc,hy-30*sc,52*sc,60*sc,col,.90*f*(1.-.5*morph),1.6)
    if morph<.5:
     for z in range(4):L(ux-16,hy-14+z*9,ux+16-(z==3)*11,hy-14+z*9,col,.75*f*a_p1,1.4)
   M('12',648,442,146,C,ease(.15,1.0,t)*a_p1,'s')
   M('篇数学手稿',648,554,30,I,ease(.38,.95,t)*a_p1,'s')
   M('8   +   3   +   1',441,648,40,I,a_p1,'t')

  # Phase 2: Clean 3-group breakdown merged right inside the left stage (timeline stays 100% live on right!)
  if morph>.05:
   groups=[
    ('08','超越数论与相关方法','沙努埃尔猜想 · 奇数点 ζ 值 · 芒福德–泰特等 8 篇',C,386),
    ('03','丢番图问题','abc 猜想 · 沃伊塔 / 邦别里–朗 · 齐尔伯–平克',B,500),
    ('01','扩展黎曼猜想','戴德金 ζ 函数的扩展黎曼猜想（推出经典情形）',G,614),
   ]
   for idx,(num,grp_t,detail,col,gy) in enumerate(groups):
    op=ease(2.65+idx*.35,3.30+idx*.35,t)
    if op<=0:continue
    # Color badge + horizontal rule + bold headline conjectures
    Z(110,gy-34,76,68,col,.14*op)
    g.framebox(110,gy-34,76,68,col,.88*op,1.6)
    M(num,148,gy,38,col,op,'t')
    T(grp_t,210,gy-16,28,col,op,'s')
    T(detail,210,gy+20,23,I,.96*op,'m',maxw=576)
    if idx<2:L(210,gy+54,782,gy+54,S,.18*op,1.)

 elif k=='beal':
  # Beal's conjecture + clean cumulative counter showing 719 -> 752 without anachronism!
  M('Aˣ  +  Bʸ  =  Cᶻ',x,374,56,I,1,'t')
  M('x，y，z 均为大于 2 的整数',x,444,25,S,.92)
  L(212,488,669,488,C,.42)
  M('2³  +  2³  =  2⁴',x,548,50,C,ease(.05,.28,p),'t')
  M('例：三个底数均含公因数 2  ·  12.14 再增 4 篇',x,628,23,I,ease(.22,.50,p),'m')

 elif k=='bio270':
  # 270 Biology Conjectures: anti-clipping starfield + $100M funding highlight pill (NO double bottom caption!)
  a=ease(.06,.48,p)
  for j,(u,v,d,b) in enumerate(sky[:1050].tolist()):
   if j>=270 and a>=1:break
   r=1.3+d*1.1
   if j>=270:
    O(142+604*u,334+310*v,r,B,.48*(1.-a))
   else:
    f=ease(.02+b*.14,.34+b*.18,p)
    xx=mix(142+604*u,167+(j%27)*21.1,f)
    yy=mix(334+310*v,452+(j//27)*19.6,f)
    col=tint(B,C,f)
    # Softened fire intensity so 270 points stay starry & crisp instead of clipping solid white!
    g.glow(xx,yy,9.5,col,.28+.08*sin(t*2+d*4))
    O(xx,yy,2.4+f*.65,tint(col,I,.75),.82+.14*sin(t*2+d*4))
  M('270',246,368,84,C,ease(.16,.44,p),'s')
  T('条公开生物学猜想',364,352,26,I,ease(.22,.48,p),'s')
  af=ease(.36,.62,p)
  g.pill('配套最高 1 亿美元研究资助',364,394,19,C,af,True)

 else:raise ValueError(k)
