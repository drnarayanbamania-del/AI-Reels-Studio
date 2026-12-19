import argparse,json,subprocess,shutil
from pathlib import Path
import cv2
from PIL import Image,ImageDraw
def main():
 p=argparse.ArgumentParser();p.add_argument("--input",default="References");p.add_argument("--output",default="Analysis/references");p.add_argument("--interval",type=float,default=2);a=p.parse_args()
 if not shutil.which("ffprobe"):raise SystemExit("Install FFmpeg; ffprobe not found.")
 src,out=Path(a.input),Path(a.output);out.mkdir(parents=True,exist_ok=True);report=[]
 vids=[x for x in src.rglob("*") if x.suffix.lower() in {".mp4",".mov",".mkv",".webm",".m4v"}]
 for v in vids:
  meta=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration:stream=codec_type,width,height","-of","json",str(v)],text=True));dur=float(meta.get("format",{}).get("duration",0))
  cap=cv2.VideoCapture(str(v));tiles=[];t=0
  while t<dur:
   cap.set(cv2.CAP_PROP_POS_MSEC,t*1000);ok,fr=cap.read()
   if ok:
    im=Image.fromarray(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB));im.thumbnail((320,568));tile=Image.new("RGB",(340,620),"white");tile.paste(im,((340-im.width)//2,8));ImageDraw.Draw(tile).text((10,590),f"{t:.1f}s",fill="black");tiles.append(tile)
   t+=max(.5,a.interval)
  cap.release();safe="".join(c if c.isalnum() or c in "-_." else "_" for c in v.stem)
  if tiles:
   cols=3;sheet=Image.new("RGB",(cols*340,((len(tiles)+cols-1)//cols)*620),"#ddd")
   for i,tile in enumerate(tiles):sheet.paste(tile,((i%cols)*340,(i//cols)*620))
   sheet.save(out/f"{safe}_contact_sheet.jpg",quality=90)
  report.append({"file":str(v),"duration_seconds":dur,"streams":meta.get("streams",[]),"sampled_frames":len(tiles)})
 (out/"reference_report.json").write_text(json.dumps(report,indent=2),encoding="utf-8");print(f"Analysed {len(vids)} references.")
if __name__=="__main__":main()
