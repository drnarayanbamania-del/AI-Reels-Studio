# AI Reels Studio — Phase 2 (Hindi + English)

Configured for local video files, YouTube Shorts + Instagram Reels, Hindi/English speech, automatic edit drafting, and mandatory final approval.

## Requirements
Windows 10/11, Python 3.10–3.12, FFmpeg/ffprobe on PATH. Node.js + Claude Code recommended. On 8GB RAM/no NVIDIA GPU, start with Whisper `tiny` or `base`.

## Install
1. Extract the project.
2. Install Python and FFmpeg; add both to PATH.
3. Run `setup.bat`.
4. Put footage in `Raw/`, references in `References/`, brand assets/licensed music in `Brand/`.
5. Open this folder in Claude Code.

## Workflow
```powershell
python Scripts/analyze_references.py
python Scripts/prepare_reel.py --input Raw --model tiny --target 40
python Scripts/approve_plan.py --plan edit_plan.json
python Scripts/render_reel.py --plan edit_plan.json --output Output/Videos/reel-001.mp4
```
Type `APPROVE` only after reviewing the edit plan and captions. The renderer blocks unapproved plans.

## Automation boundary
Automated: reference frame sampling, speech transcription, initial transcript-led cut suggestions, subtitle timing and rendering. Claude-assisted: story refinement and caption review. Publishing remains manual. Original footage is not deleted.

The initial cut selection is a simple transcript heuristic, not full AI scene understanding; inspect and refine every draft before approval.
