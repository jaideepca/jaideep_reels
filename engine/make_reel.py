#!/usr/bin/env python3
"""Render an episode to an mp4 with music.
  python3 engine/make_reel.py episodes/<file>.py --preview            -> preview.jpg (contact sheet, check before rendering)
  python3 engine/make_reel.py episodes/<file>.py reels/<name>.mp4      -> full render (scenes in parallel, concat, music)
"""
import sys, os, importlib.util, subprocess, shutil, tempfile
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import reelkit as K
from concurrent.futures import ProcessPoolExecutor
def load(path):
    spec=importlib.util.spec_from_file_location("episode",path); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); K.configure(m); return m
def render_scene(args):
    path,i,out=args; load(path); n=int(K.D[i]*30); tmp=out+".part.mp4"
    p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgra","-s",f"{K.W}x{K.H}","-r","30","-i","-","-c:v","libx264","-crf","18","-preset","veryfast","-pix_fmt","yuv420p",tmp],stdin=subprocess.PIPE)
    for f in range(n):
        s,c=K.surf(); K.frame(c,i,f/30); s.flush(); p.stdin.write(bytes(s.get_data()))
    p.stdin.close(); p.wait()
    if p.returncode!=0: raise SystemExit(f"scene {i} failed")
    os.rename(tmp,out); return out
def preview(path):
    from PIL import Image
    m=load(path); n=len(K.D); cols=4; rows=(n+cols-1)//cols
    sh=Image.new("RGB",(cols*360,rows*640),"white")
    for i in range(n):
        for k,frac in enumerate([0.85]):
            s,c=K.surf(); K.frame(c,i,K.D[i]*frac); s.flush()
            im=Image.frombuffer("RGBA",(K.W,K.H),bytes(s.get_data()),"raw","BGRA",0,1).convert("RGB").resize((360,640)); sh.paste(im,((i%cols)*360,(i//cols)*640))
    sh.save("preview.jpg",quality=90); print("wrote preview.jpg for",n,"scenes,",sum(K.D),"s")
def full(path,out):
    m=load(path); n=len(K.D); tmpd=tempfile.mkdtemp(prefix="reel_"); outs=[os.path.join(tmpd,f"s{i}.mp4") for i in range(n)]
    with ProcessPoolExecutor(2) as ex: list(ex.map(render_scene,[(path,i,outs[i]) for i in range(n)]))
    lst=os.path.join(tmpd,"list.txt"); open(lst,"w").write("".join(f"file '{o}'\n" for o in outs))
    silent=os.path.join(tmpd,"silent.mp4"); subprocess.check_call(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i",lst,"-c","copy",silent])
    dur=sum(K.D); bed=os.path.join(HERE,"bed.m4a"); tmp=out+".part.mp4"
    subprocess.check_call(["ffmpeg","-y","-loglevel","error","-i",silent,"-stream_loop","-1","-i",bed,"-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","128k","-t",str(dur),"-af",f"afade=t=in:d=1,afade=t=out:st={dur-2}:d=2","-movflags","+faststart",tmp])
    os.rename(tmp,out); shutil.rmtree(tmpd); print("wrote",out,dur,"s")
if __name__=="__main__":
    if len(sys.argv)>=3 and sys.argv[2]=="--preview": preview(sys.argv[1])
    else: full(sys.argv[1],sys.argv[2])
