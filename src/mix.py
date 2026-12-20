"""Dynamic single-pass BGM sculpting (winter LPF, Bar 74-76 tension pause, transient ducking) + phone-band SFX."""
from track import *
from scipy import signal
from scipy.io.wavfile import write
import argparse, subprocess as sp

SR=48000
N=round(DUR*60)*SR//60
TRACK=pathlib.Path.home()/'Downloads'/'bilibili_BV1WNsVz9EhB_1_%E9%9F%B3%E9%A2%91.mp4'

def smooth_window(t_arr, a, b, ramp=0.65):
 return np.clip((t_arr-a)/ramp,0.,1.)*np.clip((b-t_arr)/ramp,0.,1.)

def sound(track, out):
 fx=np.zeros((N,2),dtype=np.float32)
 duck=np.ones(N,dtype=np.float32)
 rng=np.random.default_rng(20261219)

 def put(t, w, gain, pan=.5):
  i=round(t*SR)
  if i<0:
   w=w[-i:];i=0
  n=min(len(w),N-i)
  if n>0:
   fx[i:i+n,0]+=w[:n]*(gain*math.sqrt(1.-pan))
   fx[i:i+n,1]+=w[:n]*(gain*math.sqrt(pan))

 def add_duck(t, depth_db=-2.8, hold=0.05, release=0.26):
  i0=max(0,round((t-0.012)*SR))
  i_end=min(N,round((t+hold+release)*SR))
  if i_end<=i0:return
  dt_a=(np.arange(i_end-i0)/SR)-(t-i0/SR)
  att=np.clip((dt_a+0.012)/0.012,0.,1.)
  rel=np.where(dt_a<=hold,1.,np.clip(1.-(dt_a-hold)/release,0.,1.))
  env=att*rel
  gain_lin=10**(depth_db/20.)
  duck[i0:i_end]=np.minimum(duck[i0:i_end],1.-(1.-gain_lin)*env)

 def click(t, power=.08, q=1., pan=.62):
  x=np.arange(int(.16*SR))/SR
  n=signal.sosfilt(signal.butter(2,[1200,5200],fs=SR,btype='bandpass',output='sos'),rng.normal(0,.65,len(x)))
  v=(np.sin(tau*q*1050*x)+.65*np.sin(tau*q*1720*x)+n*1.9)
  put(t,v*(1.-np.exp(-2600*x))*np.exp(-x*55),power,pan)

 def chime(t, power=.11, freq=880., pan=.5):
  x=np.arange(int(.85*SR))/SR
  v=(np.sin(tau*freq*x)+.45*np.sin(tau*freq*2.002*x)*np.exp(-x*4.5)+.20*np.sin(tau*freq*3.0*x)*np.exp(-x*8.))
  put(t,v*(1.-np.exp(-320*x))*np.exp(-x*5.2),power,pan)

 def swish(t, d, gain):
  x=np.arange(round(SR*d))/SR
  for lo,hi,pan in [(240,1200,.24),(900,5600,.76)]:
   n=signal.sosfilt(signal.butter(2,[lo,hi],fs=SR,btype='bandpass',output='sos'),rng.normal(size=len(x)))
   env=np.sin(np.pi*x/d)**1.7*np.exp(-((x-d*.66)/(.23*d))**2)
   put(t-d*.65,n/(np.std(n)+1e-6)*env,gain*(.88 if lo<400 else .58),pan)

 def riser(t_end, d, gain):
  x=np.arange(round(SR*d))/SR
  p=x/d
  # Filtered noise swell + subtle rising harmonic tone
  n=signal.sosfilt(signal.butter(2,[350,4200],fs=SR,btype='bandpass',output='sos'),rng.normal(size=len(x)))
  n/=(np.std(n)+1e-6)
  tone=np.sin(tau*(180.*x+260.*d*(p**2.6)/2.6))*.42
  env=(p**2.3)*(1.-np.exp(-22*x))*np.clip((d-x)/0.015,0.,1.)
  put(t_end-d,(n*.68+tone)*env,gain,.5)

 def impact(t, v, hero=False):
  x=np.arange(round(SR*1.05))/SR
  # Phone-band audible chest punch (135->62 Hz) + sub warmth (54 Hz) + crisp 1.4 kHz transient!
  sub=np.sin(tau*(54.*x+1.1*(1.-np.exp(-32*x))))*np.exp(-5.2*x)
  body=np.sin(tau*(68.*x+2.4*(1.-np.exp(-28*x))))*np.exp(-8.5*x)
  snap=np.sin(tau*1450.*x)*np.exp(-65.*x)*.45
  w=(sub*.55+body*.72+snap)*(1.-np.exp(-x*280))
  put(t,w,v,.5)
  if hero:add_duck(t,-3.0,0.05,0.28)

 # 1. Cold open riser right into Bar 1 (1943 first spark!)
 riser(times[0],0.85,0.11)
 impact(times[0],0.30,True)
 chime(times[0],0.11,660.,.5)

 # 2. Milestone accents aligned 100% to integer bar downbeats
 for j,h in enumerate(HIST):
  hero=j in HERO_EVENTS or j==len(HIST)-1
  if hero:
   swish(h.t,.78,.065)
   impact(h.t,.26 if j in (15,17,18,24,32,45,len(HIST)-1) else .19,True)
   click(h.t,.11,1.+.16*(j%4),.62)
  else:
   if j%2:swish(h.t,.36,.032)
   impact(h.t,.10,False)
   click(h.t,.065,1.+.14*(j%4),.64)

  if h.art in ('nobel','turingpass','medal','riemann','bio270'):
   chime(h.t,.11,880. if h.art!='riemann' else 784.,.5)
  if h.art=='go':
   for u in range(36):click(h.t+u*.093,.042,.82+.07*(u%2),.28)
   # Move 37 decisive stone slam + duck!
   click(h.t+3.83,.22,.72,.28)
   impact(h.t+3.83,.18,True)
  if h.art in ('chat','code','eliza'):
   for v in range(24):
    if v%6<4:click(h.t+.22+v*.19,.036,1.45+.20*rng.random(),.28)
  if h.art=='r1':
   # Subtle CoT step clicks + golden Aha! reflection ping
   for v in range(18):
    if v%5<3:click(h.t+.25+v*.22,.032,1.35+.18*rng.random(),.28)
   chime(h.t+1.65,.095,987.77,.35)

 # 3. Bar 74-76 dramatic pause tension ticks + massive riser into Bar 76 ChatGPT!
 for b_i in range(4):
  click(PAUSE_START+b_i*beat,.085,.9+.08*b_i,.5)
 riser(PAUSE_END,2.15,0.17)
 impact(PAUSE_END,0.36,True)
 chime(PAUSE_END,0.14,1046.5,.5)
 add_duck(PAUSE_END,-4.0,0.08,0.34)

 # 4. Riemann Phase 2 ticks (4 milestones) & Merged 12-paper Phase 2 group reveals (3 groups)
 t_rh=HIST[seq['rh']].t
 for j in range(4):
  click(t_rh+4.75+.42*j,.072,1.+.12*j,.30)
 t_dz=HIST[seq['dozen']].t
 for j in range(3):
  click(t_dz+2.90+.35*j,.082,1.08+.16*j,.32)

 # 5. EXACT RECAP beat sync: (6, 8, 10, 12, 14, 16) + final question at beat 22!
 for idx_u,u in enumerate((6,8,10,12,14,16)):
  t_u=times[-1]+beat*u
  chime(t_u,.105,659.25*(1.06**idx_u),.5)
  click(t_u,.085,1.25+.06*idx_u,.5)
 chime(times[-1]+beat*22,.13,880.,.5)
 swish(times[-1]+1.84,2.10,.055)

 # 6. Load BGM & apply smooth dynamic sculpting (Winter LPF + Bar 74-76 pause pullback + transient ducking)
 data=sp.check_output(['ffmpeg','-v','error','-i',str(track),'-vn','-ac','2','-ar',str(SR),
                       '-af','aresample=resampler=soxr:precision=28','-f','f32le','-'])
 src=np.frombuffer(data,'<f4').reshape(-1,2).copy()
 ss=min(N,len(src))
 src=src[:ss]

 # Precompute lush 1350 Hz low-pass version for AI winters & pre-ChatGPT pause!
 sos_lpf=signal.butter(4,1350.,btype='lowpass',fs=SR,output='sos')
 src_lpf=signal.sosfiltfilt(sos_lpf,src,axis=0).astype(np.float32)

 t_arr=np.arange(ss,dtype=np.float32)/SR
 muffle=np.zeros(ss,dtype=np.float32)
 dip_db=np.zeros(ss,dtype=np.float32)

 # Winter 1 (Bar 18 -> Bar 21) & Winter 2 (Bar 27 -> Bar 30): icy submerged tone
 w1=smooth_window(t_arr,stamp(18),stamp(21),0.65)
 w2=smooth_window(t_arr,stamp(27),stamp(30),0.65)
 muffle=np.maximum(muffle,0.82*np.maximum(w1,w2))
 dip_db=np.minimum(dip_db,-2.6*np.maximum(w1,w2))

 # Bar 74 -> Bar 76 dramatic pause: deep filter sweep & volume pullback, snapping open cleanly at Bar 76!
 wp_in=np.clip((t_arr-PAUSE_START)/0.42,0.,1.)
 wp_out=np.clip((PAUSE_END-t_arr)/0.045,0.,1.)  # crisp 45ms snap-open on Bar 76 downbeat!
 wp=wp_in*wp_out
 muffle=np.maximum(muffle,0.95*wp)
 dip_db=np.minimum(dip_db,-6.8*wp)

 # Blend bright & muffled BGM, apply base -4.8 dB + dynamic dip + transient sidechain ducking
 bgm_mix=src*(1.-muffle[:,None])+src_lpf*muffle[:,None]
 base_gain=np.float32(10**(-4.8/20.))
 env_gain=(base_gain*(10.**(dip_db/20.))*duck[:ss]).astype(np.float32)
 fx[:ss]+=bgm_mix*env_gain[:,None]

 # Smooth 2.0s ending cosine fade-out matching video fade-to-black + gentle 10ms head fade-in
 cut_n=int(SR*2.0)
 fx[-cut_n:]*=np.cos(np.linspace(0,pi*.5,cut_n,dtype=np.float32))[:,None]
 fx[:480]*=np.linspace(0,1,480,dtype=np.float32)[:,None]

 # Soft peak ceiling check + write 32-bit float temp WAV, then master with alimiter (-1.0 dBTP)
 tmp=pathlib.Path(out).with_suffix('.raw.wav')
 write(tmp,SR,fx)
 sp.run(['ffmpeg','-y','-v','error','-i',str(tmp),
         '-af','alimiter=limit=0.89125:attack=2:release=50:level=disabled',
         '-c:a','pcm_s24le','-ar',str(SR),str(out)],check=True)
 tmp.unlink(missing_ok=True)
 peak=20*math.log10(max(1e-6,float(np.abs(fx).max())))
 print(f'Mixed {ss} samples ({ss/SR:.2f}s), pre-limiter peak {peak:.2f} dBFS -> limited to -1.0 dBTP: {out}')

if __name__=='__main__':
 a=argparse.ArgumentParser()
 a.add_argument('--music',type=pathlib.Path,default=TRACK)
 a.add_argument('--out',default='mix.wav')
 args=a.parse_args()
 sound(args.music,args.out)
