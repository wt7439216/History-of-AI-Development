from track import *
from later import late

def arrow(g,x,y,u,v,c=C,a=1,w=2):
 rot=math.atan2(y-v,x-u)
 g.line(x,y,u,v,c,a,w)
 for f in (-.5,.5):g.line(u,v,*polar(u,v,12,rot+f),c,a,w)

def stars(g,x,y,r,t,n=270,shape=0):
 z=t*.32
 for i in range(n):
  u=2*i/n-1;phi=i*2.39996+z
  rr=sqrt(1-u*u)
  xx=rr*cos(phi);yy=u;depth=rr*sin(phi)
  if shape==1:
   xx*=.71+.27*u; yy*=1.18
  s=1+.15*depth;v=x+xx*r*s;q=y+yy*r*s
  g.dot(v,q,1.65+depth*.89,C if depth>0 else B,.66+.29*depth)

def typeon(g,words,x,y,sz,time,c=I,style='m',width=665):
 part=words[:max(0,math.ceil(time*len(words)))]
 if part:g.txt(part,x,y,sz,c,1,style,maxw=width)
 if 0<time<1:
  off=g.label(part,sz,style)[0] if part else 0
  g.rect(x+off+9,y-sz/2,3.5,sz,c,.92)

def wave(g,x,y,d,t,c=B,w=4,h=65,f=0):
 for j in range(d):
  q=j/(d-1)
  z=(.16+.84*abs(cos(7*q+f+t*.83)))*(.18+.82*abs(sin(49*q+t*5.2)*cos(15*q-.8*t+f)))
  v=h*z*sin(pi*q)**.6
  g.line(x+w*j,y-v,x+w*j,y+v,c,.9,w*.58)

def grid(g,x,y,w,h,n,m,c=S,a=.25):
 for j in range(m+1):g.line(x,y+h*j/m,x+w,y+h*j/m,c,a,1)
 for j in range(n+1):g.line(x+w*j/n,y,x+w*j/n,y+h,c,a,1)

def neural(g,s,layers,reverse=False,solo=False):
 t=s.local;nc=len(layers)
 phase=t/2.55;blink=phase%1
 back=reverse and int(phase)%2==1
 c=B if back else C
 pts=[[(166+i*555/(nc-1),490+55*(j-(k-1)/2)+6*sin(.89*t+i+j)) for j in range(k)] for i,k in enumerate(layers)]
 for i,(a,b) in enumerate(zip(pts,pts[1:])):
  p=blink*(nc-1)-i
  if back:p=(1-blink)*(nc-1)-i
  for k,r in enumerate(a):
   for j,h in enumerate(b):
    if solo and (k+j*3)%5==0:continue
    g.line(*r,*h,c,.16+.09*sin(j*5+k),1.4)
    if 0<p<1 and (k*7+j)%3!=1:
     g.fire(mix(r[0],h[0],p),mix(r[1],h[1],p),2.6,c,.96)
 for i,layer in enumerate(pts):
  z=abs(i-(nc-1)*((1-blink) if back else blink))
  for x,y in layer:
   g.dot(x,y,11,D);g.ring(x,y,11,c,.88,1.7);g.fire(x,y,3+6*sat(1-z),c,.92)
 if reverse:
  g.center('反向修正' if back else '正向计算',440,656,26,c,.87)
  arrow(g,565 if back else 310,613,310 if back else 565,613,c,.68)

def draw(g,s):
 k=s.h.art;p=s.p;t=s.local
 x=441;y=492;c=s.col;T=g.txt;M=g.center;F=g.fire;L=g.line;O=g.dot;Q=g.ring;P=g.path;Z=g.rect

 if k=='neuron':
  v=(t/2.48)%1;hit=sat(1-abs(v-.51)*5)
  for j in range(5):
   h=354+68*j;a=188+abs(j-2)*15
   P([(a,h),(455,y)],C,.5,2)
   Q(a,h,10,C,.9,2);F(a,h,4,C,.75)
   q=E((v-.027*j)*2.46)
   if 0<q<1:F(mix(a,455,q),mix(h,y,q),6,C)
  Q(455,y,47,C,.39,1.4);Q(455,y,32,C,.83,2)
  Q(455,y,40+58*hit,C,hit*.66,1.7);F(455,y,13+10*hit,A)
  L(505,y,728,y,C,.74,2)
  if v>.47:F(mix(507,730,E((v-.46)/.51)),y,7,C)
  M('0' if v<.51 else '1',639,413,74,C,1,'t')
  M('Σ',455,y,43,D,1,'t');M('输入',213,663,25,S,.76);M('输出',637,663,25,S,.76)

 elif k=='test':
  for j in [-1,1]:
   a=x+j*209;v=.5+.5*sin(t*2.6*j)
   for n in range(3):Q(a,y,66+19*n+v*6,B if j<0 else C,.75-.23*n,1.6)
   M('A' if j<0 else 'B',a,y,86,I,.98,'t')
   for n in range(6):
    a1=mix(a,x,.54+.055*n)
    O(a1,y,2.8,C,.2+.8*abs(sin(t*3+n*.6)))
  for j in range(19):L(x,328+j*18,x,336+j*18,I,.28,1.4)
  O(x,y,30,D);M('?',x,y,56,C,1,'t')
  M('人，还是机器？',x,652,29,I,ease(.4,1.5,t),'s')

 elif k=='name':
  M('A  P R O P O S A L   F O R   T H E',x,347,19,C,.78,'d')
  M('Dartmouth Summer Research Project',x,405,37,I,.94,'t')
  L(145,446,738,446,C,.47)
  M('Artificial',x,502,69,C,1,'i')
  M('Intelligence',x,580,74,C,1,'i')
  v=ease(.25,2.2,t);L(251,636,251+382*v,636,C,.83,2);F(251+382*v,636,3,C,v)

 elif k in ('classify','xor'):
  both=k=='classify';cx=306 if both else x;sy=486
  grid(g,cx-148,sy-138,296,276,8,8)
  if both:
   pts=[(-114,-90),(-86,-10),(-65,-70),(-34,-94),(-76,25),(84,66),(30,104),(28,40),(100,-34),(112,6)]
   for i,(u,v) in enumerate(pts):
    if i<5:F(cx+u,sy+v,7,B)
    else:Q(cx+u,sy+v,8,C,1,3)
   z=.82-1.51*ease(0,2.5,t)+.18*sin(t*4)*(1-ease(2.5,5.2,t))
   d=44*sin(t*2.1)*(1-ease(2,4.8,t))
   # Upgraded dark-blueprint etching shader for Mark I schematic!
   g.photo(0,645,y-10,208)
   M('Mark I 蓝图 · 1960',645,618,21,tint(S,C,.4),.85,'m')
   P([(cx-134,sy-134*z+d),(cx+134,sy+134*z+d)],I,.89,2.4,6)
  else:
   for i in (-1,1):
    for j in (-1,1):
     if i==j:Q(cx+i*108,sy+j*100,14,C,1,3)
     else:F(cx+i*108,sy+j*100,10,B)
   z=t*.86;v=cos(z)*168;d=sin(z)*168;L(cx-v,sy-d,cx+v,sy+d,I,1,2.3,8)
   M('0',250,382,28,C);M('1',636,382,28,B);M('0',636,583,28,C);M('1',250,583,28,B)
   M('X O R',cx,662,24,S,.83,'d')

 elif k=='eliza':
  msgs=['我最近总是睡不着。','为什么说你最近总是睡不着？','可能是因为工作。','你想多谈谈工作吗？']
  for j,l in enumerate(msgs):
   v=(p*5.2-j)/.67;h=362+j*82
   u='我' if j%2==0 else 'ELIZA'
   if v>=0:
    T(u,118,h,23,C if j%2 else S,.92,'m')
    L(203,h-16,203,h+16,C if j%2 else B,.53,2.5)
    typeon(g,l,231,h,31,v,I if j%2==0 else C,'m',556)

 elif k=='chat':
  # Archival Sam Altman 2022.11.30 Launch Tweet Card + live multi-turn chat below!
  a_card=ease(0.,.45,t)
  Z(116,326,658,154,tint(D,C,.06),.95*a_card)
  g.framebox(116,326,658,154,C,.58*a_card,1.4)
  O(156,364,19,C,.22*a_card);Q(156,364,19,C,.75*a_card,1.4);M('SA',156,364,18,C,a_card,'d')
  T('Sam Altman',190,354,22,I,a_card,'b');T('@sama · 2022.11.30',338,354,19,S,.78*a_card,'d')
  T('today we launched ChatGPT. try talking with it here:',190,398,21,I,.94*a_card,'t',maxw=560)
  T('今天我们上线了 ChatGPT，来和它聊聊吧。',190,440,22,C,.92*a_card,'m',maxw=560)
  # Multi-turn dialogue below tweet card
  msgs=['为什么天是蓝色的？','大气对短波蓝光的散射更强。','说简单点。','空气更容易把蓝光撒向四面八方。']
  for j,l in enumerate(msgs):
   v=(p*5.4-j-.35)/.65;h=516+j*44
   u='我' if j%2==0 else 'AI'
   if v>=0:
    T(u,124,h,21,C if j%2 else S,.92,'m')
    L(176,h-12,176,h+12,C if j%2 else B,.55,2.2)
    typeon(g,l,198,h,25,v,I if j%2==0 else C,'m',575)

 elif k=='winter':
  phase=t*.12
  for i in range(6):
   ang=i*pi/3+phase
   tx,ty=polar(x,y,140,ang);L(x,y,tx,ty,B,.76,2)
   for j in range(3):
    a,b=polar(x,y,44+28*j,ang)
    for z in (-1,1):
     d=ang+z*pi/3;e,f=polar(a,b,52-8*j,d)
     L(a,b,e,f,B,.78,1.65);O(e,f,2.8,I,.7)
   F(tx,ty,4,B)
  for n,(a,b,d,r) in enumerate(sky[:170].tolist()):
   u=127+610*a+20*cos(t+b*15)
   h=(b*365+t*(21+42*d))%365+300
   O(u,h,1+r*2.4,B,.9*(sin(pi*(h-300)/365))**.75)
  F(x,y,9,B);g.glow(x,y,232,B,.17)
  M('第一次寒冬 · 约 6 年',x,660,25,B,.88,'s')

 elif k=='winter2':
  # Differentiated Winter 2: Expert-system rule tree freezing & fracturing (Pass 1 lines -> Pass 2 opaque boxes!)
  poses=[(191,y),(423,395),(423,585),(671,351),(671,445),(671,543),(671,637)]
  crack=ease(.12,.68,p)
  moved=[(u,v+crack*(11 if i%2 else -8)*(1 if i>0 else .15)) for i,(u,v) in enumerate(poses)]
  # Pass 1: draw all connector lines underneath first (using shifted node centers + subtle freeze fracture gap)
  for i,(u,v) in enumerate(moved):
   if i:
    a,b=moved[(i-1)//2];q=(a+u)*.5
    gap=crack*7.
    if gap>.8:
     P([(a,b),(q,b),(q,(b+v)*.5-gap)],B,(.62-.28*crack),1.7)
     P([(q,(b+v)*.5+gap),(q,v),(u,v)],B,(.62-.28*crack),1.7)
    else:
     P([(a,b),(q,b),(q,v),(u,v)],B,.62,1.7)
  # Pass 2: draw 100% opaque dark boxes ON TOP so connectors terminate cleanly at box borders!
  for i,(u,v) in enumerate(moved):
   Z(u-68,v-26,136,52,D,1.0)
   g.framebox(u-68,v-26,136,52,B,.72-.20*crack,1.35)
   M(['订单','规则库','推理机','维护','成本','僵化','退潮'][i],u,v,23,tint(I,B,.55),.90-.20*crack)
  # Falling snow + 3 quiet warm golden sparks underneath (neural nets still alive!)
  for n,(a,b,d,r) in enumerate(sky[:140].tolist()):
   u=127+610*a+18*cos(t+b*14)
   h=(b*350+t*(24+40*d))%350+310
   O(u,h,1+r*2.2,B,.82*(sin(pi*(h-310)/350))**.75)
  for sx,sy in [(240,625),(440,645),(610,618)]:
   F(sx,sy,3.2+1.2*sin(t*3+sx),C,.55+.35*sin(t*2.4+sy))

 elif k=='rules':
  poses=[(191,y),(423,395),(423,585),(671,351),(671,445),(671,543),(671,637)]
  for i,(u,v) in enumerate(poses):
   if i:
    a,b=poses[(i-1)//2];q=(a+u)*.5
    pts=[(a,b),(q,b),(q,v),(u,v)]
    active=i in [1,4] if int(t/3)%2==0 else i in [2,5]
    P(pts,C,.89 if active else .26,2)
    if active:F(*pathpoint(pts,((t/3)%1)*2-(i>2)),5,C)
  for i,(u,v) in enumerate(poses):
   Z(u-72,v-30,144,60,D);g.framebox(u-72,v-30,144,60,C,.64)
   M(['订单','存储','接口','硬盘','磁带机','串口','并口'][i],u,v,28,I)

 elif k=='backprop':neural(g,s,[4,5,4,2],True)

 elif k=='gammon':
  g.framebox(157,334,563,318,C,.71,2.5)
  for j in range(12):
   a=184+j*45+(18 if j>=6 else 0)
   for ge in [-1,1]:
    h=493+154*ge
    P([(a-19,h),(a,h-122*ge),(a+19,h)],C if j%2 else B,.6,2)
  for j,h,n in [(0,-1,2),(11,1,2),(5,-1,5),(6,1,5),(7,-1,3),(4,1,3),(11,-1,5),(0,1,5)]:
   for i in range(n):
    a=184+j*45+(18 if j>=6 else 0);b=493+(135-29*i)*h
    z=1-abs(2*((t/3.7)%1)-1)
    if (j,h,i)==(0,-1,1):a+=135*E(z);b-=40*sin(pi*z)
    O(a,b,14,C if (h<0)==(j in (0,7,6,4)) else B);Q(a,b,10,D,.53)
  # Fix: solid dark badge behind TD so vertical bar never strikes through text!
  L(438,335,438,648,C,.61,5)
  O(438,490,28,D,1);Q(438,490,28,C,.82,1.6)
  M('TD',438,490,26,I,1,'d')

 elif k=='blue':
  # Upgraded warm-graded cropped Deep Blue archival photo!
  g.photo(1,264,y-2,298)
  M('3½',496,481,93,C,1,'t');M('–',604,476,64,S,.81,'t');M('2½',706,481,93,I,1,'t')
  M('深蓝',495,576,26,C);M('卡斯帕罗夫',692,576,24,S)
  for i in range(6):
   v=ease(.25+.62*i,.75+.62*i,t);O(460+i*54,384,8,[B,C,S,S,S,C][i],v)

 elif k=='digit':
  x0=180;y0=340;scale=23
  arr=['001111100','011000110','110000011','110000011','011000011','001111111','000000011','000000110','000000110','000001100','001111000','011100000','000000000']
  h=(t*3.6)%18
  for j,row in enumerate(arr):
   for i,ch in enumerate(row):
    xx=x0+i*scale;yy=y0+j*scale
    Z(xx,yy,20,20,I,.84 if ch=='1' else .095)
  g.framebox(x0+scale*(2+2*sin(t*4)),y0+scale*min(10,h),69,69,C,1,3)
  for j in range(4):
   g.framebox(464+j*17,410-j*8,79,153,B,.5+j*.15,1.6)
  arrow(g,396,484,445,484,C);arrow(g,607,484,646,484,C)
  M('9',706,480,151,C,ease(.38,1.35,t),'t')
  M('输入',282,669,23,S);M('特征',530,669,23,S);M('分类',706,669,23,S)

 elif k=='stack':neural(g,s,[5,6,5,4,3,2],False,True)

 elif k=='images':
  for j in range(4):
   for i in range(8):
    cx=175+i*76;cy=367+j*80
    v=.5+.5*cos(t*2+.9*i+j*1.35);a=.32+.63*v
    g.framebox(cx-34,cy-34,68,68,C,.19)
    z=(i*3+j)%5;h=C if z%2==0 else B
    if z==0:
     P([(cx-20,cy+18),(cx-20,cy-20),(cx-17,cy+1),(cx+16,cy+1),(cx+16,cy+18)],h,a,2.8)
     L(cx-16,cy+2,cx-16,cy+18,h,a,2.5)
    elif z==1:
     g.arc(cx-10,cy+6,11,pi,tau,h,a,2.8,20);g.arc(cx+12,cy+6,11,pi,tau,h,a,2.8,20)
    elif z==2:
     L(cx-25,cy-9,cx+25,cy-9,h,a,3);g.arc(cx,cy+16,22,pi,tau,h,a,2.5,20)
    elif z==3:
     P([(cx-23,cy+14),(cx-8,cy-15),(cx+2,cy),(cx+10,cy-14),(cx+24,cy+14),(cx-23,cy+14)],h,a,2)
    else:Q(cx,cy,17,h,a,2.3);O(cx,cy,6,h,a)

 elif k=='bars':
  for j,(name,num) in enumerate([('亚军',26.2),('AlexNet',15.3)]):
   a=171;h=414+j*142;v=ease(.08+j*.45,1.5+j*.45,t)
   T(name,a,h-40,28,S);Z(a,h,540,27,S,.09)
   Z(a,h,540*v*num/30,27,B if not j else C,.86)
   T(f'{num}%',a+555*v*num/30+12,h+13,39,I,1,'d')

 elif k=='arcade':
  for j in range(4):
   for i in range(12):
    if (j*12+i)*.1>p*4 or (i+j*3)%5:Z(187+43*i,337+24*j,38,18,[C,A,B,G][j],.87)
  v=t*.85%2;u=(t*.42)%2;dx=202+460*(1-abs(u-1));dy=444+176*(1-abs(v-1))
  Z(dx-62,638,125,9,I,.95);F(dx,dy,8,C)
  for q in range(9):O(202+460*(1-abs(u-q*.004-1)),444+176*(1-abs(v-q*.008-1)),5,C,.2-q*.02)

 elif k=='go':
  # Subtle warm wooden board tint + SOLID readable black stones with specular highlight!
  moves='pd dp cd qp op oq nq pq cn fq mp qn ic dj po qo cp cq bq co bp bo do bn dq ep dr cm jp cg ed qf qe pf nd pi oj'.split()
  Z(196,304,366,366,tint(D,C,.05),.85)
  grid(g,208,316,342,342,18,18,C,.54)
  for j,m in enumerate(moves):
   u=208+(ord(m[0])-97)*19;v=316+(ord(m[1])-97)*19
   a=ease(j*.093,j*.093+.15,t) if j!=36 else ease(3.76,3.92,t)
   if a<=.001:continue
   if j%2:  # White stone
    O(u,v,8.8,I,a);O(u-2.5,v-2.5,2.4,(1,1,1),.6*a)
   else:    # Solid slate-black stone with crisp rim & highlight so it never looks hollow!
    O(u,v,8.9,(.11,.15,.20),a)
    O(u-2.6,v-2.6,2.3,(.48,.58,.68),.75*a)
    Q(u,v,8.7,C if j==36 else (.58,.66,.74),.95*a if j==36 else .65*a,1.7 if j==36 else 1.05)
  if t>3.76:
   a37=ease(3.76,3.95,t)
   Q(u,v,13+8*(1+sin(t*4)),C,a37,2.0);F(u,v,3.2,C,a37);L(u+15,v,612,v,C,a37,1.6)
  M('第 37 手',688,486,31,C,ease(3.52,3.95,t),'s')
  M('4 : 1',687,566,52,I,ease(4.10,4.55,t),'t')

 elif k in ('attention','bert'):
  if k=='attention':
   # Archival paper plaque cleanly separated at top (y=312..374); arcs peak at y=448 -> 74px clean air!
   Z(150,312,582,62,tint(D,C,.05),.92);g.framebox(150,312,582,62,C,.46,1.2)
   M('Attention Is All You Need',441,334,24,I,.96,'t')
   M('Vaswani et al.  ·  Google Brain  ·  2017',441,359,17,C,.82,'d')
   y_row=556
  else:
   y_row=y
  labels=['小猫','爬上','树枝','，','它','睡着了'] if k=='attention' else ['夜空','中','一','轮','？','高悬']
  for i,w in enumerate(labels):
   a=166+i*108
   if k=='bert' and i==4 and p>.52:w='明月'
   M(w,a,y_row,32,C if i==4 else I,1,'s')
   if i==4:continue
   h=-1 if i<4 else 1
   level=(abs(i-4)*16+18) if k=='attention' else (abs(i-4)*23+24)
   if k=='attention' and h>0:level=24
   offset_y=28 if k=='attention' else 34
   path=[(mix(a,598,n/48),y_row+h*(offset_y+level*sin(n/48*pi))) for n in range(49)]
   bright=.95 if (i==0 or k=='bert') else .34
   P(path,C if i==0 else B,bright,1.85)
   F(*pathpoint(path,(t*.5+.16*i)%1),3.8,C,bright)
  Q(598,y_row,44,C,.85,1.65)
  if k=='attention':
   M('ChatGPT 里的「T」，就来自这里',441,662,24,C,ease(1.3,2.1,t),'m')

 elif k=='fewshot':
  for j,(a,b) in enumerate([('海','sea'),('月','moon'),('星','star')]):
   h=366+122*j;M(a,284,h,49,I,1,'s');arrow(g,367,h,509,h,C,.68)
   if j<2 or p>.44:M(b,607,h,55,C,ease(.42,.60,p) if j==2 else 1,'i')
   else:M('?',607,h,42,C,.8,'t')

 elif k=='fold':
  v=ease(.03,.64,p);prev=None
  pts=[]
  for i in range(196):
   a=i*tau/195;z=.7*cos(3*a)
   u0=sin(a)+2*sin(2*a);u1=cos(a)-2*cos(2*a)
   xx=mix(150+3*i,x+86*(u0*cos(t*.46)+z*sin(t*.46)),v)
   yy=mix(y+25*sin(8*a+t),y+54*u1,v)
   pts.append((xx,yy))
   if prev:L(*prev,xx,yy,tint(C,B,.5+.5*sin(a*2)),.94,6+z*3)
   prev=(xx,yy)
  for j in range(0,195,5):O(*pts[j],4,I,.86)
  F(*pathpoint(pts,(.23*t)%1),5,C)

 elif k=='draw':
  v=ease(.05,.72,p)
  for i in [-1,1]:
   L(x+i*71,551,x+i*93,645,C,v,6)
   L(x+i*47,545,x+i*42,622,C,v*.76,4)
  for i in range(18):
   rr=1-i*.033
   pts=[(x+rr*(90-29*cos(a*.09817))*sin(a*.09817),470-rr*134*cos(a*.09817)) for a in range(65)]
   P(pts,tint(G,C,i/18),(.98 if i==0 else .31)*ease(0,.22+i*.021,p),2)
  g.arc(x,542,95,0,tau,C,v,4,64,28);g.glow(x,513,69,A,v*.8)
  O(x,513,33,A,.88*v)

 elif k=='diffuse':
  # Sharper, unmistakably recognizable mountain-sunrise + lake reflection emerging from random noise!
  v=ease(.06,.74,p)
  g.framebox(144,332,594,322,C,.45*v,1.4)
  for j,(a,b,w,d) in enumerate(sky[:2200].tolist()):
   # Initial noise box
   nx=154+574*a;ny=342+302*b
   # Target structured composition: sun disc (15%), twin alpine peaks (55%), water reflection (30%)
   if j<330:  # Glowing golden sun disc
    ang=tau*a;rr=sqrt(b)*48
    tx=555+rr*cos(ang);ty=422+rr*sin(ang)
    col=tint(A,I,.45)
   elif j<1540:  # Sharp alpine mountain silhouette (two peaks)
    tx=154+574*a
    pk1=145*exp(-((a-.32)/.17)**2)
    pk2=110*exp(-((a-.66)/.15)**2)
    ridge=556-pk1-pk2
    ty=mix(ridge,556,b**.75)
    col=tint(B,C,sat((556-ty)/160)*.55) if b<.22 else tint(B,D,.45)
   else:  # Calm water shimmer & golden sun reflection
    tx=154+574*a
    ty=562+78*b
    ref=exp(-((tx-555)/(28+52*b))**2)
    col=tint(B,C,ref)
   xx=mix(nx,tx,v);yy=mix(ny,ty,v)
   O(xx,yy,2.1 if j>=330 else 2.6,col,.35+.55*v)
  # Soft horizon & sun halo once denoised
  if v>.45:
   g.glow(555,422,95,A,.35*ease(.45,.85,v))
   L(150,558,732,558,C,.55*ease(.45,.85,v),1.5)

 else:
  late(g,s)
