from track import *

def late(g,s):
 from exhibits import arrow,grid,wave,stars,typeon
 k=s.h.art;p=s.p;t=s.local
 x=441;y=492;c=s.col;T=g.txt;M=g.center;F=g.fire;L=g.line;O=g.dot;Q=g.ring;P=g.path;Z=g.rect

 if k=='vision':
  for j in range(2):
   u=137+j*346;h=360;w=255
   v=1 if j==0 else ease(.18,.55,p)
   g.framebox(u,h,w,257,C,v)
   L(u,h+37,u+w,h+37,C,v)
   for d in range(3):O(u+15+d*14,h+18,3,C,v)
   if j==0:
    g.framebox(u+23,h+60,w-46,90,I,.8)
    L(u+23,h+60,u+w-23,h+150,I,.5);L(u+w-23,h+60,u+23,h+150,I,.5)
    for i in range(3):L(u+23,h+178+20*i,u+183-19*i,h+178+20*i,I,.8,2)
   else:
    Z(u+23,h+60,w-46,90,B,.22*v);O(u+156,h+92,16,C,v)
    P([(u+23,h+150),(u+73,h+89),(u+133,h+150),(u+183,h+100),(u+232,h+150)],B,v,2)
    Z(u+23,h+176,w-46,6,I,.7*v);Z(u+23,h+193,w-86,5,I,.54*v);Z(u+23,h+214,56,20,C,.95*v)
  arrow(g,413,488,463,488,C,ease(0,.25,p),2)

 elif k=='movie':
  # Sora: cinematic perspective camera dolly over continuous height field
  hz=427;z0=.69
  g.glow(x,hz-5,167,C,.35)
  Q(x,hz,62,C,.83,2);O(x,hz,60,C,.14)
  for j in range(43,-1,-1):
   z=(j+1-(t*3%1))*.11+z0
   pts=[]
   for i in range(67):
    f=(i-33)/33;u=x+f*310
    zz=f*z
    e=.22+.56*(sin(zz*4+z*2.7)+1)+.13*cos(zz*11+z*6)
    m=sat((abs(f)-.14)*2.1)
    h=hz+130/z-98*m*e/(.34*z+.52)
    pts.append((u,h))
   P(pts,tint(C,B,sat(z/3)),sat(1.15-z/5)*.53,1.28)
  for i in [-1,1]:
   for j in [-1,1]:
    u=x+i*323;h=y+j*161;P([(u-39*i,h),(u,h),(u,h-38*j)],S,.83,2.3)
  O(176,366,6,R,.55+.43*sin(t*4))
  T('REC 00:60',192,366,18,R,.86,'u')

 elif k=='world':
  # Genie 4: BRAND-NEW interactive branching world model (distinct from Sora!)
  # Isometric glowing world tiles materialize dynamically ahead of an active player agent + WASD keycaps!
  cx=441;cy=476
  steer=sin(t*1.15)
  # Dynamic perspective road/grid tiles spawning into view as player moves forward
  for row in range(11,-1,-1):
   depth=(row+1.-(t*2.6%1))/12.
   sc=1./(.38+depth*2.3)
   ry=348+225*sc
   shift_x=-steer*135*(1.-depth)
   for col in range(-5,6):
    tx=cx+shift_x+col*88*sc
    if tx<138 or tx>744:continue
    fade=sat(1.-depth*1.05)*ease(0.,.25,1.-depth)
    if abs(col)<=1:
     # Interactive glowing pathway tiles
     tw=40*sc;th=16*sc
     P([(tx-tw,ry),(tx,ry-th),(tx+tw,ry),(tx,ry+th),(tx-tw,ry)],C,fade*.85,1.4)
    elif (col+row)%2==0:
     # Procedurally generated vertical world structures / trees / arches materializing on the sides
     bh=(26+24*abs(sin(col*3.1+row*1.7)))*sc
     bw=18*sc
     Z(tx-bw*.5,ry-bh,bw,bh,tint(B,G,.4),.24*fade)
     g.framebox(tx-bw*.5,ry-bh,bw,bh,tint(B,C,.35),fade*.78,1.2)
  # Active player beacon + steering trajectory arc
  F(cx,582,6.5,C,1.);Q(cx,582,16+4*sin(t*5),C,.7,1.5)
  traj=[(cx+steer*65*(v/16)**1.6,582-v*11) for v in range(17)]
  P(traj,C,.75,2.2,6)
  # Interactive keycap cluster cleanly above h.note
  active_key=0 if steer<-.25 else (2 if steer>.25 else 1)
  for idx_k,(lbl,kx) in enumerate([('←',366),('↑',441),('→',516)]):
   on=(idx_k==active_key)
   Z(kx-22,614,44,36,C if on else D,.24 if on else .85)
   g.framebox(kx-22,614,44,36,C if on else S,.95 if on else .45,1.6 if on else 1.1)
   M(lbl,kx,632,22,I if on else S,1. if on else .7,'m')

 elif k=='sound':
  for u in (162,482):wave(g,u,496,68,t,B if u==162 else C,3.9,101,(u-162)*.006)
  M('0.32 s',445,351,48,C,1,'t')
  L(379,402,506,402,C,.8);L(379,395,379,409,C);L(506,395,506,409,C)
  M('说话',295,641,26,B);M('回应',611,641,26,C)

 elif k=='reason':
  for j in range(4):
   for i in range(2**j):
    u=177+166*j;h=y+(i+.5-2**j/2)*332/(2**j)
    good=i==[0,1,2,5][j]
    v=ease(.05+j*.14,.22+j*.14,p)
    if j:
     d=y+(i//2+.5-2**(j-1)/2)*332/2**(j-1)
     L(u-166,d,u,h,C if good else B,v*(1 if good else .5),2.2 if good else 1.45)
     if good:F(mix(u-166,u,v),mix(d,h,v),5,C)
    if good:F(u,h,8,C,v)
    else:Q(u,h,7,B,v,2)
  M('✓',735,y+61,41,C,ease(.58,.70,p),'m')

 elif k=='r1':
  # DeepSeek-R1: Top = Visible <think> Chain-of-Thought + Aha! self-reflection; Bottom = Open-weight distillation!
  a_box=ease(0.,.22,p)
  Z(126,320,630,174,tint(D,C,.04),.94*a_box)
  g.framebox(126,320,630,174,C,.58*a_box,1.4)
  Z(126,320,630,36,C,.10*a_box)
  L(126,356,756,356,C,.38*a_box,1.1)
  T('<think>',146,338,19,C,.95*a_box,'u')
  T('公开思维链 · 自我反思与纠错',254,338,19,tint(I,C,.35),.88*a_box,'m')
  steps_cot=[
   ('01','先按常规思路展开推导……',B,0.04,0.22),
   ('02','等等，这一步符号错了！回头换对称性重算',C,0.24,0.46),
   ('03','重新验证通过 → 输出准确解答  </think>  ✓',G,0.48,0.68),
  ]
  for idx_c,(num,txt_c,col_c,p0,p1) in enumerate(steps_cot):
   cy_c=386+idx_c*41
   v_c=sat((p-p0)/max(.01,p1-p0))
   if v_c>0:
    T(num,146,cy_c,19,col_c,.90,'d')
    # Highlight "Aha!" self-reflection step #2 with subtle warm pulse
    if idx_c==1 and v_c>.15:
     Z(188,cy_c-15,550,30,C,.10*ease(0.,.4,v_c))
     F(178,cy_c,3.0,C,ease(0.,.5,v_c))
    typeon(g,txt_c,196,cy_c,22,v_c,I if idx_c==0 else col_c,'m',540)

  # Bottom half: Open-weight teacher sphere -> 4 distilled small models
  a_d=ease(.26,.50,p)
  if a_d>0:
   g.alpha*=a_d
   stars(g,244,588,58,t,420)
   for j in range(4):
    cy_s=536+j*35;u_s=626
    stars(g,u_s,cy_s,14,t+j,45)
    pts=[(312,588),(444,588),(518,cy_s),(604,cy_s)]
    P(pts,C,.46,1.3);F(*pathpoint(pts,(p*2.2+j*.11)%1),3.5,C)
   M('R1 开源权重',244,666,21,C,.94,'m')
   M('蒸馏小模型',626,666,21,S,.92,'m')
   M('思维链蒸馏',416,548,18,tint(S,C,.45),.86,'m')
   g.alpha/=a_d

 elif k=='code':
  # Faster typing + higher contrast terminal syntax
  g.framebox(138,338,606,306,B,.62,1.5)
  Z(138,338,606,42,B,.10)
  L(138,380,744,380,B,.48);T('TERMINAL  ·  claude',166,359,19,I,.92,'u')
  rows=[('> run tests',S),('FAIL   total([2, 3]) = 2',(1,.52,.42)),('-  return values[0]',(1,.58,.48)),('+  return sum(values)',(.48,.96,.78)),('PASS   total([2, 3]) = 5',(.48,.96,.78))]
  for j,(m,h) in enumerate(rows):
   v=p*6.6-j
   if v>=0:typeon(g,m,171,412+j*48,28,min(v*2.2,1),h,'u')

 elif k=='medal':
  for j,(score,yr,u) in enumerate([(28,2024,271),(35,2025,605)]):
   cx=S if not j else C
   v=ease(j*.18,.25+j*.18,p)
   Q(u,y,124,cx,.22,2.5)
   g.arc(u,y,124,-pi/2,-pi/2+tau*score/42*v,cx,.98,6,84)
   F(*polar(u,y,124,-pi/2+tau*score/42*v),5,cx)
   M(str(score),u-22,y-12,80,cx,v,'t');M('/42',u+55,y-1,32,I,.84,'t')
   M(str(yr),u,550,24,S,.94,'d')
   M('银牌水平' if not j else '金牌水平',u,654,27,cx,.96)

 elif k=='contest':
  for j in range(12):
   u=189+(j%6)*100;v=412+(j//6)*121
   a=ease(.045*j,.045*j+.11,p)
   Q(u,v,37,G,.28+a*.66,2)
   M(chr(65+j),u,v,34,I,1-a,'t')
   P([(u-15,v),(u-3,v+14),(u+17,v-12)],G,a,4.2)
  M('12 / 12',x,642,46,C,ease(.38,.60,p),'d')

 elif k=='cursor':
  for j in range(2):
   u=172+229*j;h=356+57*j
   Z(u,h,309,211,D,1);g.framebox(u,h,309,211,C if j else B,.83)
   L(u,h+34,u+309,h+34,C if j else B,.53)
   for i in range(3):O(u+19+i*14,h+17,3,C if j else B,.76)
   for i in range(4):Z(u+25,h+63+i*25,245-i*23,5,S,.54)
  v=ease(.12,.52,p);u=mix(248,616,v);h=mix(573,596,v)-115*sin(pi*v)
  Z(560,563,123,44,G if p>.54 else C,.92);M('完成' if p>.54 else '保存',620,585,23,D)
  if .52<p<.72:Q(u,h,48*(p-.52)/.20,C,(.72-p)*5,3)
  P([(u,h),(u+3,h+42),(u+15,h+30),(u+31,h+29),(u,h)],I,1,3)

 elif k=='geometry':
  pts=[(x+87*i+43.5*(j%2)-21.75,y+j*87*sqrt(3)/2) for i in range(-2,3) for j in range(-2,3) if abs(i)+abs(j)<4]
  for i,u in enumerate(pts):
   for b in pts[:i]:
    if abs(math.dist(u,b)-87)<.1:L(*u,*b,B,.49,1.7)
  h=int(8+p*8);o=pts[h]
  for u in pts:
   if abs(math.dist(u,o)-87)<.1:L(*u,*o,C,1,3)
   F(*u,4.5,C if math.dist(u,o)<88 else I)
  Q(*o,87,C,.65,1.7);F(*o,7,C)
  M('d = 1',718,492,37,C,.93,'i')

 elif k in ('packing','quant'):
  quantum=k=='quant'
  a=t*.37;ca=cos(a);sa=sin(a);nodes=[];coords={}
  for i in range(-2,3):
   for j in range(-2,3):
    for l in range(-2,3):
     if not quantum and ((i+j+l)%2 or i*i+j*j+l*l>8):continue
     f=(ca*i+sa*j);h=-sa*i+ca*j
     u=x+51*f;b=y+49*(l*.89+h*.39);z=h*.89-l*.39
     nodes.append((z,u,b,i,j,l));coords[(i,j,l)]=(u,b)
  if quantum:
   for z,u,b,i,j,l in nodes:
    for m in [(i+1,j,l),(i,j+1,l),(i,j,l+1)]:
     if m in coords:L(u,b,*coords[m],B,.25+.04*z,1.15)
  for z,u,b,i,j,l in sorted(nodes):
   r=35.4 if not quantum else 3.5
   color=tint(B,C,.5+.17*z)
   if quantum:
    F(u,b,r,color,.64+.29*cos(z*3+t*3+i))
   else:
    O(u,b,r,D,1);O(u,b,r,color,.16+.036*z)
    Q(u,b,r,color,.79+.06*z,1.53)
    g.glow(u-11,b-11,29,color,.48)
    O(u-10,b-13,3.5,I,.56)
  if quantum:M('Lean 4',729,617,29,C,1,'d')

 elif k=='flow':
  for i in range(45):
   pts=[]
   for j in range(88):
    z=j/87;u=(z-.5)*626;v=(i-22)*4.32
    d=math.hypot(u,v);rot=4.2*exp(-d*d/19100)*(.83+.16*sin(t*1.52))
    xx=u*cos(rot)-v*sin(rot);yy=u*sin(rot)+v*cos(rot)+19*sin(.018*u-t*1.8)
    pts.append((x+xx,y+yy))
   P(pts,B if i<22 else C,.47,1.44)
   F(*pathpoint(pts,(t*.23+i*.061)%1),2.61,B if i<22 else C)

 elif k=='needle':
  r=62
  def tip(z):return (x+r*(2*cos(2*z)+cos(4*z)),y+r*(2*sin(2*z)-sin(4*z)))
  P([tip(i*pi/180) for i in range(181)],B,.62,1.5)
  for j in range(111):
   z=(p+.12)*pi-j*.008
   if z<0:break
   q=(x+r*cos(2*z),y+r*sin(2*z))
   u,v=polar(*q,2*r,-z),polar(*q,2*r,pi-z)
   L(*u,*v,C if j<44 else B,.47*(1-j/111)**1.5,1.65)
   if j==0:
    L(*u,*v,I,1,3.2,12);F(*u,6,C);F(*v,6,C)
  M('Kakeya',726,640,32,C,1,'i')

 elif k=='live':
  g.framebox(150,337,441,304,C,.77,2)
  for i in range(13):
   pts=[(166+j*6.4,358+20*i+10*sin(.2*j+t*.65+.3*i)+4*sin(.37*j+t)) for j in range(64)]
   P(pts,B,.31,1.44)
  path=[(184,575),(252,458),(317,488),(403,368),(459,455),(556,422)]
  P(path,C,.86,3)
  for pt in path:O(*pt,6,C)
  u,v=pathpoint(path,ease(.06,.82,p))
  F(u,v,8,C);Q(u,v,26+6*sin(t*5),C,.71,2)
  wave(g,621,490,41,t,C,3.7,93)

 else:raise AssertionError(k)
