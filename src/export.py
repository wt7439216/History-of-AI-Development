"""Package the lossless timeline data, mux chapters and create an AVC 1080p playback copy."""
from indexer import *
import subprocess as sp

def run(*args):
 print('FFmpeg',args[-1],flush=True)
 sp.run(['ffmpeg','-y','-v','error','-hide_banner',*map(str,args)],check=True)

def deliver(w,d):
 make_index(d)
 common=['-map_metadata','1','-metadata','title='+TITLE,'-metadata','date=2026-12-19','-map_chapters','1','-movflags','+faststart']
 run('-i',w/'master.mp4','-i',d/'chapters.ffmeta','-i',w/'score.m4a',
     '-map','0:v:0','-map','2:a:0','-metadata:s:a:0','language=zho','-c','copy',*common,d/(VIDEO+'_4K60.mp4'))
 run('-hwaccel','cuda','-hwaccel_output_format','cuda','-i',d/(VIDEO+'_4K60.mp4'),'-i',d/'chapters.ffmeta',
     '-map','0:v:0','-map','0:a:0','-vf','scale_cuda=1920:1080:interp_algo=lanczos',
     '-c:v','h264_nvenc','-preset','p6','-tune','hq','-rc','vbr','-b:v','0','-cq','18',
     '-spatial-aq','1','-aq-strength','8','-temporal-aq','1',
     '-maxrate','28M','-bufsize','56M','-rc-lookahead','24','-bf','3','-g','180',
     '-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv',
     '-c:a','copy',*common,d/(VIDEO+'_1080p60.mp4'))
 (d/'chapters.ffmeta').replace(w/'chapters.ffmeta')

if __name__=='__main__':
 p=argparse.ArgumentParser()
 p.add_argument('work',type=pathlib.Path);p.add_argument('dest',type=pathlib.Path)
 args=p.parse_args();deliver(args.work,args.dest)
