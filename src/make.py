from exhibits import *
from science import exhibit
import argparse, subprocess as sp, time
from PIL import Image

def plate(g,s,a):
 i=s.i;h=s.h;u=s.local
 n,j,title,formula=next(e for e in reversed(eras) if e[0]<=i)
 fade=(1.-ease(.945,1.,s.p))*ease(-.025,.045,s.p)
 left=101;boss=s.col
 g.alpha=a
 g.txt('AI 发展史',left,86,32,I,.93,'s')
 g.line(279,70,279,101,C,.55,1.3)
 g.txt(j,310,86,27,boss,.94,'d')
 g.txt(title,365,86,27,I,.84)
 g.line(left,128,788,128,I,.23,1.)
 g.line(left,128,101+687*s.f/(len(HIST)-1),128,boss,.92,2.2)
 g.fire(101+687*s.f/(len(HIST)-1),128,3.2,boss)

 g.alpha=a*fade
 # Title + Date + Domain Tag Pill (gold highlight when prefixed with *)
 g.txt(h.title,left-2,212+10*(1.-ease(0,.38,u)),64,I,1,'s',maxw=705)
 g.txt(date_of(h.k),left+1,286,29,boss,1,'d')
 if h.tag:
  gold=h.tag.startswith('*')
  tag_txt=h.tag[1:] if gold else h.tag
  date_w=g.label(date_of(h.k),29,'d')[0]
  g.pill(tag_txt,left+date_w+24,286,19,C if gold else boss,.95,gold)

 # Period math formula watermark in Cambria Math (supports ∇, ∂, Σ, ζ, subscripts cleanly!)
 g.txt(formula,918,308,46,I,.125,'math',maxw=560)

 if h.art in ('riemann','dozen','beal','bio270','papers','nobel','turingpass','metr','cinema','sandbox'):
  exhibit(g,s)
 else:
  draw(g,s)

 # Single clean caption line above horizontal divider (never double-stacked!)
 if h.note:
  g.center(h.note,445,720,24,tint(S,boss,.52),.94,'m',705)
 g.line(left,768,788,768,S,.24,1.)

 one,two=h.one,h.two
 if h.art=='riemann':
  # Smooth phase 2 subtitle swap on 4-bar Riemann+Unforced-NS exhibit
  second=ease(4.35,4.95,u)
  if second>.5:
   one='Lean 已核验逻辑链条，数学界仍在梳理思路；'
   two='克雷所重申审慎评估，大奖认定尚无时间表。'
  g.alpha*=abs(second*2.-1.)
 g.txt(one,left,844,37,I,1,'m',maxw=735)
 g.txt(two,left,910,37,I,1,'m',maxw=735)
 g.alpha=1.

def endfilm(g,s):
 t=s.t-times[-1];pop=lambda b:ease(b*beat,b*beat+.48,t)
 g.alpha=pop(1.5)
 g.numbers(date_of('end'),1810,126,92,I)
 g.txt('资料截至',1800,214,24,C,.95,'m',1)
 g.txt('时间，开始加速。',104,108,64,I,1,'s')
 g.txt('距上一项',969,124,25,C,.92,'m',1)
 g.line(105,162,969,162,C,.46)
 g.alpha=1.

 # Clean landmark callouts along the 74% flat span (zero collision with RECAP or right wall!)
 tags=[
  (0,0,76),(2,0,144),(6,0,76),(8,0,142),(11,0,78),
  (15,0,82),(17,0,150),(18,0,222),(24,-18,98)
 ]
 for n,(idx,off,h) in enumerate(tags):
  x,y=map_date(s,days[idx],ys[idx]);a=pop(3.5+n*.75)
  if a<=0:continue
  g.line(x,y,x,y-h+22,C,a*.42,1.3)
  g.fire(x,y,4,C,a)
  g.center(HIST[idx].short,x+off,y-h+8*(1.-a),23,C if idx==24 else I,a,'m',150)
  g.center(info[HIST[idx].k][0][:4],x+off,y-h-31,20,C,a*.86,'d')

 # Steep vertical wall callouts (staggered cleanly above ChatGPT with zero overlap!)
 for n,(idx,title) in enumerate([(32,'2025.03  通过图灵测试'),(45,'2026.11  黎曼猜想'),(46,'12.12  12 篇手稿'),(49,'12.17  270 生物猜想')]):
  x,y=map_date(s,days[idx],ys[idx]);a=pop(10+2*n)
  if a<=0:continue
  yy2=608-n*88
  g.path([(x-10,y),(x-40,yy2),(x-58,yy2)],C,a*.68,1.5)
  g.txt(title,x-70,yy2,24,C if n>=1 else I,a,'m',1)

 # 6 accelerating RECAP rows (beats 6, 8, 10, 12, 14, 16 -> exact 1:1 sync with mix.py!)
 for j,(key,label) in enumerate(RECAP):
  cue=6+j*2
  a=pop(cue);y=198+j*48
  if a<=0:continue
  rise=8*(1.-a)
  if j:g.line(259,y-48,259,y-48+48*a,C,.49,1.5)
  g.fire(259,y,2.8+1.8*(1.-a),C,a)
  if a<1:g.ring(259,y,3+18*a,C,1.-a,1.8)
  g.txt(date_of(key),106,y+rise,25,tint(S,C,.33),a,'d')
  g.txt(label,286,y+rise,30,I,a,'s',maxw=520)
  if j:
   g.txt(str(recap_gap(j)),919,y+rise,41,C,a,'t',1)
   g.txt('天',969,y+rise,28,C,a,'s',1)
  else:
   g.txt('起点',969,y+rise,25,S,a*.86,'m',1)
  x,yp=map_date(s,days[seq[key]],ys[seq[key]])
  pulse=math.sin(math.pi*sat((t-cue*beat)/(2.9*beat)))
  if pulse>.001:
   g.fire(x,yp,5.8,C,pulse)
   g.ring(x,yp,10+23*pulse,C,pulse*.75,1.7)

 # Reconstructed 74% vs 26% bottom brackets — centered inside each span, zero mid-gap collision!
 xx,_=map_date(s,days[24],ys[24])
 h_br=896
 a0=pop(8);a1=pop(12)
 if a0>0:
  g.path([(110,h_br-12),(110,h_br),(xx-8,h_br),(xx-8,h_br-12)],S,a0*.62,1.6)
  g.center('人工神经元模型  →  ChatGPT ： 约 79 年',(110+xx-8)*.5,952,33,I,a0,'s')
 if a1>0:
  g.path([(xx+8,h_br-12),(xx+8,h_br),(1800,h_br),(1800,h_br-12)],C,a1*.90,2.0)
  g.center(f'ChatGPT  →  今天 ： {calendar("end")-calendar("58"):,} 天',(xx+8+1800)*.5,952,38,C,a1,'s')

 # Final resonant question positioned cleanly in open upper-middle space!
 if t>beat*22:
  a=pop(22)
  g.glow(1280,320,300,C,.10*a,80)
  g.txt('下一次突破，还要等多久？',106,506,46,C,a,'s',scale=.98+.02*a)
 g.alpha=1.

def render(g,t,still=False,poster=False):
 if poster:
  s=moment(times[-1]+4.0)
  g.begin(0.,0.6,0.,0.,(1618.,316.),1.)
  air(g,s)
  cover_art(g,0.,True)
  return g.finish(still)

 s=moment(t)
 if t<times[0]+.06:
  col_p=ease(times[0]-.58,times[0]+.02,t)
  g.begin(t,mix(.6,s.heat,col_p),s.ice*col_p,s.beat*col_p,(mix(1618.,s.x,col_p),mix(316.,s.y,col_p)),mix(1.,s.end,col_p))
  air(g,moment(times[-1]+4.0) if col_p<.5 else s)
  cover_art(g,t,False)
 else:
  g.begin(t,s.heat,s.ice,s.beat,(s.x,s.y),s.end)
  air(g,s)
 show=ease(times[0]-.08,times[0]+.24,t)
 if show>.001:
  a_plate=show*(1.-ease(times[-1]-.30,times[-1]+.45,t))*(1.-ease(PAUSE_START-.30,PAUSE_START+.12,t)+ease(PAUSE_END-.08,PAUSE_END+.22,t))
  a_plate=sat(a_plate)
  if a_plate>.001 and not s.in_pause:
   plate(g,s,a_plate)
  clock(g,s,show*(1.-ease(PAUSE_START-.18,PAUSE_START+.18,t)+ease(PAUSE_END-.12,PAUSE_END+.18,t)))
  timeline(g,s,show)
  foot(g,s,a_plate)
  if s.in_pause:
   accel_interlude(g,s)
  if s.flash>.002:
   g.rect(-2,-2,1924,1084,I,s.flash)
  if t>times[-1]:
   endfilm(g,s)
  # Smooth 2.0s synchronized fade-to-black matching 2.0s audio fadeout
  if t>DUR-2.0:
   g.rect(-2,-2,1924,1084,(0,0,0),ease(DUR-2.0,DUR-.08,t))
 return g.finish(still)

def preview(g,spec,prefix):
 if spec=='all':
  tests=[0.0, 2.0]+[h.t+(times[i+1]-h.t)*.45 for i,h in enumerate(HIST[:-1])]+[PAUSE_START+2.1, times[-1]+4.0, times[-1]+14.0]
 else:
  tests=[float(z) if z[0]!='#' else times[int(z[1:])]+2.6 for z in spec.split(',')]
 for j,t in enumerate(tests):
  pic=render(g,t,True);pic.save(prefix+f'{j:02}.jpg',quality=94,subsampling=0)
  print(j,round(t,2),g.pen,len(g.shapes),flush=True)

def cut(g,args):
 w=g.w;h=g.h;f=args.fps
 start=args.start;stop=args.stop if args.stop else round(DUR*f)
 # Enabled spatial-aq + temporal-aq to preserve smooth dark gradients!
 encoder=[
  '-c:v','h264_nvenc','-preset','p5','-tune','hq','-rc','vbr','-cq','17','-b:v','0',
  '-maxrate','100M','-bufsize','200M','-spatial-aq','1','-aq-strength','8','-temporal-aq','1',
  '-rc-lookahead','24','-bf','3','-g',str(f*3)
 ]
 cmd=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pixel_format','yuv420p','-s',str(w)+'x'+str(h),
      '-framerate',str(f),'-i','pipe:0']+encoder+['-color_primaries','bt709','-color_trc','bt709',
      '-colorspace','bt709','-color_range','tv','-an',args.out]
 proc=sp.Popen(cmd,stdin=sp.PIPE)
 a=time.monotonic();last=a
 try:
  for frame in range(start,stop):
   data=render(g,frame/f)
   proc.stdin.write(data)
   b=time.monotonic()
   if b-last>8 or frame in [start+60,stop-1]:
    print('%d / %d   t %.2f   %.2f fps   %.1f elapsed   %.1f remaining    atlas y %s'%(frame+1,stop,frame/f,(frame-start+1)/(b-a),b-a,(stop-frame-1)*(b-a)/(frame-start+1),g.pen[1]),flush=True)
    last=b
 finally:
  proc.stdin.close();q=proc.wait()
 if q:raise RuntimeError('ffmpeg exit '+str(q))

if __name__=='__main__':
 p=argparse.ArgumentParser()
 p.add_argument('--width',type=int,default=3840);p.add_argument('--fps',type=int,default=60)
 p.add_argument('--check');p.add_argument('--cover',action='store_true')
 p.add_argument('--start',type=int,default=0);p.add_argument('--stop',type=int)
 p.add_argument('--out',default='silent.mp4');args=p.parse_args()
 g=Stage(args.width)
 if args.check:preview(g,args.check,args.out)
 elif args.cover:
  im16=render(g,0.,True,True)
  im16.save(args.out)
  p_out=pathlib.Path(args.out)
  w43=im16.height*4//3;m=(im16.width-w43)//2
  im16.crop((m,0,m+w43,im16.height)).save(p_out.with_name(p_out.stem+'_4x3'+p_out.suffix))
 else:cut(g,args)
