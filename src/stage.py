"""Linear scene coordinates 1920 x 1080. OpenGL 16-bit float analytic strokes, textured type and light."""
import os, sys, math, random, time, pathlib, functools
from math import pi,tau,cos,sin,sqrt,exp,log
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
import moderngl as gl
from PIL import Image,ImageFont
ROOT=pathlib.Path(__file__).resolve().parent
W,H=1920,1080
C=(1,.817,.48)
A=(1,.657,.26)
I=(1,.963,.862)
B=(.41,.82,.95)
S=(.81,.844,.86)
D=(.036,.058,.077)
R=(1,.40,.26)
G=(.42,.91,.75)
def mix(x,y,a):return x+(y-x)*a
def sat(x):return max(0.,min(1.,x))
def E(x):
 x=sat(x);return x*x*(3-2*x)
def ease(a,b,t):return E((t-a)/(b-a))
def tint(x,y,a):return tuple(mix(u,v,a) for u,v in zip(x,y))
def polar(x,y,r,a):return (x+r*cos(a),y+r*sin(a))
def pathpoint(path,f):
 f=sat(f)*(len(path)-1);i=min(len(path)-2,int(f))
 return tuple(mix(u,v,f-i) for u,v in zip(path[i],path[i+1]))
class Stage:
 def __init__(self,w):
  h=w*9//16;self.w=w;self.h=h
  self.ctx=c=gl.create_standalone_context(require=330)
  # 16-bit half-float framebuffer prevents 8-bit dark-gradient & glow banding
  self.frame=c.texture((w,h),4,dtype='f2')
  self.frame.filter=(gl.LINEAR,gl.LINEAR)
  self.dest=c.framebuffer([self.frame])
  self.yuv=c.simple_framebuffer((w//4,h*3//2),components=4)
  vert='''#version 330
  out vec2 uv;
  void main(){
   vec2 v=vec2((gl_VertexID<<1)&2,gl_VertexID&2);
   uv=v;gl_Position=vec4(2.*v-1.,0.,1.);
  }'''
  def load(f):return (ROOT/f).read_text('utf-8')
  self.bg=c.program(vertex_shader=vert,fragment_shader=load('space.glsl'))
  self.back=c.vertex_array(self.bg,[])
  self.pack=c.program(vertex_shader=vert,fragment_shader=load('pack.glsl'))
  self.flush=c.vertex_array(self.pack,[])
  self.program=p=c.program(vertex_shader=load('forms.vert'),fragment_shader=load('forms.frag'))
  p['px'].value=1920/w
  self.cap=65536
  self.buf=c.buffer(reserve=16*4*self.cap,dynamic=True)
  self.mesh=c.vertex_array(p,[(self.buf,'4f 4f 4f 4f /i','box','data','color','tex')])
  self.fontmap=c.texture((12288,12288),1,dtype='f1')
  self.fontmap.filter=(gl.LINEAR,gl.LINEAR)
  self.fontmap.repeat_x=False;self.fontmap.repeat_y=False
  p['letters'].value=0
  self.arch=[]
  for num,pattern in enumerate(['Mark*','Deep*']):
   photo=Image.open(next((ROOT/'archive').glob(pattern))).convert('RGB')
   tx=c.texture(photo.size,3,photo.tobytes());tx.build_mipmaps();tx.use(1+num)
   self.arch.append(tx)
  p['photoA'].value=1;p['photoB'].value=2
  self.pen=[2,2,0];self.cache={};self.shapes=[];self.alpha=1;self._seed=0.
  c.blend_func=gl.ONE,gl.ONE_MINUS_SRC_ALPHA
  print('Raster (16f)',w,h,c.info['GL_RENDERER'],flush=True)
 def begin(self,t,heat,frost,hit,lead,focus):
  self.alpha=1;self.shapes.clear();self._seed=float(t*60.%1000.)
  self.dest.use()
  c=self.ctx;c.disable(gl.BLEND)
  self.bg['time'].value=t
  self.bg['state'].value=(heat,frost,hit,focus)
  self.bg['sun'].value=lead
  self.back.render(gl.TRIANGLES,vertices=3)
  c.enable(gl.BLEND)
 def finish(self,save=False):
  self.fontmap.use(0)
  for i,k in enumerate(self.arch):k.use(i+1)
  a=np.asarray(self.shapes,dtype=np.float32)
  if len(a)>self.cap:
   self.cap=max(self.cap*2,len(a)+4096)
   self.buf.orphan(16*4*self.cap)
  if len(a):
   self.buf.write(a)
   self.mesh.render(gl.TRIANGLE_STRIP,vertices=4,instances=len(a))
  if save:
   raw=np.frombuffer(self.dest.read(components=4,dtype='f2'),dtype=np.float16).reshape(self.h,self.w,4).astype(np.float32)
   # Apply tiny TPDF dither when converting 16f to 8-bit still image
   rng=np.random.default_rng(20261219)
   dither=(rng.random((self.h,self.w,1),dtype=np.float32)+rng.random((self.h,self.w,1),dtype=np.float32)-1.)*(0.6/255.)
   rgb=np.clip(raw[...,:3]+dither,0.,1.)
   return Image.fromarray((rgb*255.+.5).astype(np.uint8),'RGB')
  self.ctx.disable(gl.BLEND);self.frame.use(0);self.yuv.use()
  self.pack['frameSeed'].value=self._seed
  self.flush.render(gl.TRIANGLES,vertices=3)
  return self.yuv.read(components=4)
 def line(self,x,y,u,v,c=I,a=1,w=1.5,glow=0):
  if a>.001:self.shapes.append((x,y,u,v,0,w,glow,0,*c,a*self.alpha,0,0,0,0))
 def path(self,pts,c=I,a=1,w=1.5,glow=0):
  if a<.001:return
  ext=(0,w,glow,0,*c,a*self.alpha,0,0,0,0)
  self.shapes.extend((x,y,u,v,*ext) for (x,y),(u,v) in zip(pts,pts[1:]))
 def ring(self,x,y,r,c=C,a=1,w=1.4):
  if a>.001 and r>0:self.shapes.append((x,y,r,r,1,w,0,0,*c,a*self.alpha,0,0,0,0))
 def dot(self,x,y,r,c=C,a=1):
  if a>.001 and r>0:self.shapes.append((x,y,r,r,2,0,0,0,*c,a*self.alpha,0,0,0,0))
 def rect(self,x,y,w,h,c=I,a=1,ang=0):
  if w>0 and h>0 and a>.001:self.shapes.append((x+w/2,y+h/2,w/2,h/2,3,0,0,ang,*c,a*self.alpha,0,0,0,0))
 def glow(self,x,y,r,c=C,a=1,ry=None):
  if r>0 and a>.001:self.shapes.append((x,y,r,ry or r,4,0,0,0,*c,a*self.alpha,0,0,0,0))
 def fire(self,x,y,r=4,c=C,a=1):
  self.glow(x,y,9*r,c,a*.56);self.glow(x,y,3.8*r,c,a*.95)
  self.dot(x,y,r,tint(c,I,.86),a)
 def flare(self,x,y,r,c=C,a=1):
  self.glow(x,y,r*32,c,a*.22,r*.72);self.glow(x,y,r*14,c,.3*a,r*2)
  self.fire(x,y,r,c,a)
 def arc(self,x,y,r,a1=0,a2=tau,c=C,a=1,w=1.4,n=48,r2=None):
  self.path([(x+r*cos(mix(a1,a2,i/n)),y+(r2 or r)*sin(mix(a1,a2,i/n))) for i in range(n+1)],c,a,w)
 def framebox(self,x,y,w,h,c=I,a=1,th=1.3):
  self.path([(x,y),(x+w,y),(x+w,y+h),(x,y+h),(x,y)],c,a,th)
 def pill(self,s,x,y,sz=20,c=C,a=1,gold=False):
  if not s or a<=.001:return 0.
  w=self.label(s,sz,'m')[0]
  pw=w+28;ph=sz+14
  self.rect(x,y-ph/2,pw,ph,c,.18*a if gold else .10*a)
  self.framebox(x,y-ph/2,pw,ph,c,.85*a if gold else .58*a,1.4 if gold else 1.1)
  self.txt(s,x+14,y,sz,I if gold else c,a,'m')
  return pw
 def photo(self,i,x,y,h,a=1):
  aspect=self.arch[i].width/self.arch[i].height
  if i==1:aspect*=(0.78/0.91)
  w=aspect*h
  self.shapes.append((x,y,w/2,h/2,6+i,0,0,0,1,1,1,a*self.alpha,0,0,1,1))
  self.framebox(x-w/2-5,y-h/2-5,w+10,h+10,C,.45*a)
 def label(self,s,sz,font):
  key=(s,sz,font)
  if key in self.cache:return self.cache[key]
  ft=fontface(sz,font)
  lut=self.pen
  mask=ft.getmask(str(s),'L')
  w,h=mask.size;x,y,maxh=lut
  if x+w+4>12288:x,y,maxh=2,y+maxh+5,0
  if w>12284 or y+h>12286:raise ValueError((w,y,s))
  if w*h:self.fontmap.write(bytes(mask),viewport=(x,y,w,h))
  lut[:]=[x+w+5,y,max(maxh,h)]
  self.cache[key]=(w/2,h/2,x/12288,y/12288,w/12288,h/12288)
  return self.cache[key]
 def txt(self,s,x,y,sz,c=I,a=1,font='m',align=0,maxw=2000,scale=1.,ang=0):
  if not s or a<=.001:return
  w,h,u,v,p,q=self.label(s,sz,font)
  z=scale*min(1,maxw/max(1,w));w*=z;h*=z
  self.shapes.append((x+(.5-align)*w,y,w/2,h/2,5,0,0,ang,*c,a*self.alpha,u,v,p,q))
 def center(self,s,x,y,sz,c=I,a=1,font='m',maxw=2000,scale=1.,ang=0):self.txt(s,x,y,sz,c,a,font,.5,maxw,scale,ang)
 def numbers(self,s,x,y,sz,c=I,a=1,align=1,scale=1):
  m=[.524 if k!='.' else .242 for k in s];d=sz*scale
  x-=align*sum(m)*d
  for k,q in zip(s,m):
   self.center(k,x+q*d/2,y+(.297*d if k=='.' else 0),sz,c,a,'t',scale=scale)
   x+=q*d
@functools.lru_cache(None)
def fontface(sz,font):
 candidates={
  'm':['Noto Sans SC Medium (TrueType).otf','msyh.ttc'],
  'r':['msyh.ttc'],
  's':['NotoSerifSC-VF.ttf','STSong.ttf','simsun.ttc'],
  'b':['Noto Sans SC Bold (TrueType).otf','msyhbd.ttc'],
  't':['times.ttf','georgia.ttf'],
  'i':['timesi.ttf','georgiai.ttf'],
  'd':['bahnschrift.ttf','arial.ttf'],
  'u':['consola.ttf','cour.ttf'],
  'k':['simkai.ttf'],
  'h':['NotoSerifSC-VF.ttf','STSong.ttf','msyhbd.ttc'],
  'math':['cambria.ttc','timesi.ttf'],
 }
 for p in candidates[font]:
  try:
   if font=='math' and p.endswith('.ttc'):
    f=ImageFont.truetype(p,int(sz*2),index=1)
   else:
    f=ImageFont.truetype(p,int(sz*2))
   if font=='s' and 'VF' in p:f.set_variation_by_axes([660])
   elif font=='h' and 'VF' in p:f.set_variation_by_axes([900])
   return f
  except OSError:continue
 raise OSError(f'No font found for {font}: {candidates[font]}')
