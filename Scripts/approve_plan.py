import argparse,json
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument("--plan",default="edit_plan.json");a=p.parse_args();f=Path(a.plan);d=json.loads(f.read_text(encoding="utf-8"))
if not d.get("segments"):raise SystemExit("No segments to approve.")
print("Source:",d["source"]);print("Estimated duration:",d.get("estimated_duration_seconds"))
for i,s in enumerate(d["segments"],1):print(f"{i}. {s['start']:.2f}s – {s['end']:.2f}s")
if input("Review plan and captions. Type APPROVE to authorize rendering: ").strip()=="APPROVE":
 d["approved"]=True;f.write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding="utf-8");print("Approved.")
else:print("Cancelled; remains unapproved.")
