import argparse,json
from pathlib import Path
from faster_whisper import WhisperModel
EXT={".mp4",".mov",".mkv",".webm",".m4v"}
HOOK=("क्यों","कैसे","जानिए","देखिए","गलती","जरूरी","लेकिन","सच","how","why","secret","mistake","important","stop")
def stamp(t):
 ms=int(t*1000);h,ms=divmod(ms,3600000);m,ms=divmod(ms,60000);s,ms=divmod(ms,1000);return f"{h:02}:{m:02}:{s:02},{ms:03}"
def main():
 p=argparse.ArgumentParser();p.add_argument("--input",default="Raw");p.add_argument("--file");p.add_argument("--model",default="tiny",choices=["tiny","base","small","medium"]);p.add_argument("--target",type=float,default=40);a=p.parse_args()
 vids=sorted(x for x in Path(a.input).rglob("*") if x.suffix.lower() in EXT)
 src=Path(a.file) if a.file else (vids[0] if vids else None)
 if not src or not src.exists():raise SystemExit("No local video found. Put a file in Raw/ or pass --file.")
 print(f"Transcribing {src} with CPU/int8 Whisper {a.model}; language auto-detection enabled.")
 model=WhisperModel(a.model,device="cpu",compute_type="int8");segments,info=model.transcribe(str(src),vad_filter=True,beam_size=3);rows=list(segments)
 data=[{"start":round(s.start,3),"end":round(s.end,3),"text":s.text.strip()} for s in rows]
 if not data:raise SystemExit("No speech detected; use Claude/manual plan for silent footage.")
 out=Path("Analysis/transcripts");out.mkdir(parents=True,exist_ok=True);stem=src.stem
 (out/f"{stem}.json").write_text(json.dumps({"file":str(src.resolve()),"language":info.language,"language_probability":info.language_probability,"segments":data},ensure_ascii=False,indent=2),encoding="utf-8")
 (out/f"{stem}.txt").write_text("\n".join(x["text"] for x in data),encoding="utf-8")
 srt=[]
 for i,x in enumerate(data,1):srt += [str(i),f"{stamp(x['start'])} --> {stamp(x['end'])}",x["text"],""]
 (out/f"{stem}.srt").write_text("\n".join(srt),encoding="utf-8")
 chunks=[]
 for x in data:
  st=max(0,x["start"]-.18);en=x["end"]+.22
  if chunks and st-chunks[-1]["end"]<1.15 and en-chunks[-1]["start"]<9:chunks[-1]["end"]=en;chunks[-1]["items"].append(x)
  else:chunks.append({"start":st,"end":en,"items":[x]})
 for c in chunks:
  txt=" ".join(x["text"] for x in c["items"]).lower();c["score"]=sum(2 for w in HOOK if w.lower() in txt)+min(len(txt)/100,2);c["duration"]=c["end"]-c["start"]
 selected=[];total=0
 for c in sorted(chunks,key=lambda z:(-z["score"],z["start"])):
  if total+c["duration"]<=a.target or not selected:selected.append(c);total+=c["duration"]
  if total>=a.target:break
 selected.sort(key=lambda z:z["start"]);cuts=[];caps=[];offset=0
 for c in selected:
  cuts.append({"start":round(c["start"],3),"end":round(c["end"],3)})
  for x in c["items"]:caps.append((offset+x["start"]-c["start"],offset+x["end"]-c["start"],x["text"]))
  offset+=c["duration"]
 plan={"source":str(src.resolve()),"title":src.stem,"approved":False,"target_platforms":["YouTube Shorts","Instagram Reels"],"language":f"Detected {info.language}; check Hindi-English code-switching","segments":cuts,"captions_srt":"edit_plan.srt","estimated_duration_seconds":round(offset,1),"render":{"width":1080,"height":1920,"fps":30,"font":"Nirmala UI"},"review_required":["Check story/context and cuts","Proofread Hindi/English captions","Check subject crop and UI-safe margins"]}
 Path("edit_plan.json").write_text(json.dumps(plan,ensure_ascii=False,indent=2),encoding="utf-8")
 subs=[]
 for i,(st,en,txt) in enumerate(caps,1):subs += [str(i),f"{stamp(st)} --> {stamp(en)}",txt,""]
 Path("edit_plan.srt").write_text("\n".join(subs),encoding="utf-8")
 print(f"Draft created: edit_plan.json; {offset:.1f}s; detected language {info.language}. NOT APPROVED.")
if __name__=="__main__":main()
