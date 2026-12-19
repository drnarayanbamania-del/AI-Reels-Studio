import argparse,json,subprocess,shutil,tempfile
from pathlib import Path
def run(c):subprocess.run([str(x) for x in c],check=True)
def main():
 p=argparse.ArgumentParser();p.add_argument("--plan",required=True);p.add_argument("--output",required=True);p.add_argument("--music");p.add_argument("--srt");a=p.parse_args()
 if not shutil.which("ffmpeg"):raise SystemExit("FFmpeg not found.")
 pp=Path(a.plan).resolve();d=json.loads(pp.read_text(encoding="utf-8"))
 if d.get("approved") is not True:raise SystemExit("BLOCKED: plan is not approved. Run Scripts/approve_plan.py after reviewing.")
 src=Path(d["source"]);src=src if src.is_absolute() else (pp.parent/src).resolve()
 if not src.exists():raise SystemExit(f"Missing source: {src}")
 out=Path(a.output).resolve();out.parent.mkdir(parents=True,exist_ok=True);w,h,fps=1080,1920,30
 with tempfile.TemporaryDirectory() as td:
  td=Path(td);clips=[]
  for i,s in enumerate(d["segments"]):
   c=td/f"{i:03}.mp4";vf=f"scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},fps={fps},setsar=1"
   run(["ffmpeg","-y","-ss",s["start"],"-to",s["end"],"-i",src,"-vf",vf,"-c:v","libx264","-preset","veryfast","-crf","20","-c:a","aac","-b:a","160k",c]);clips.append(c)
  listing=td/"list.txt";listing.write_text("".join(f"file '{x.as_posix()}'\n" for x in clips),encoding="utf-8")
  joined=td/"joined.mp4";run(["ffmpeg","-y","-f","concat","-safe","0","-i",listing,"-c","copy",joined]);cur=joined
  srt=Path(a.srt).resolve() if a.srt else (pp.parent/d.get("captions_srt","")).resolve()
  if srt.exists():
   sub=td/"sub.mp4";spath=str(srt).replace("\\\\","/").replace(":","\\\\:")
   font=d.get("render",{}).get("font","Nirmala UI");style=f"FontName={font},FontSize=18,PrimaryColour=&H00FFFFFF,OutlineColour=&H00101010,BorderStyle=1,Outline=2,Alignment=2,MarginV=190"
   run(["ffmpeg","-y","-i",cur,"-vf",f"subtitles='{spath}':force_style='{style}'","-c:v","libx264","-preset","veryfast","-crf","20","-c:a","copy",sub]);cur=sub
  if a.music:
   music=Path(a.music).resolve()
   if not music.exists():raise SystemExit("Music file missing.")
   mix=td/"mix.mp4";run(["ffmpeg","-y","-i",cur,"-stream_loop","-1","-i",music,"-filter_complex","[1:a]volume=0.10[m];[0:a][m]amix=inputs=2:duration=first[a]","-map","0:v","-map","[a]","-c:v","copy","-c:a","aac","-shortest",mix]);cur=mix
  run(["ffmpeg","-y","-i",cur,"-c","copy","-movflags","+faststart",out])
 report={"output":str(out),"source":str(src),"approved":True,"platforms":d["target_platforms"],"resolution":"1080x1920","fps":30,"music":bool(a.music),"captions":srt.exists()}
 out.with_name(out.stem+"_report.json").write_text(json.dumps(report,indent=2),encoding="utf-8");print("Rendered:",out)
if __name__=="__main__":main()
