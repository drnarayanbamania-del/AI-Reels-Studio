# AI Reels Studio — Phase 2 (Hindi + English)

Configured for local video files, YouTube Shorts + Instagram Reels, Hindi/English speech, automatic edit drafting, and mandatory final approval.

## Requirements
Windows 10/11, Python 3.10–3.12, FFmpeg/ffprobe on PATH. Node.js + Claude Code recommended. On 8GB RAM/no NVIDIA GPU, start with Whisper `tiny` or `base`.

## Install
1. Extract ZIP.
2. Install Python and FFmpeg; add both to PATH.
3. Run `setup.bat`.
4. Put footage in `Raw/`, references in `References/`, brand assets/licensed music in `Brand/`.
5. Open this folder in Claude Code.

## Workflow
```powershell
python Scripts/analyze_references.py
python Scripts/prepare_reel.py --input Raw --model tiny --target 40
# Review edit_plan.json and edit_plan.srt, then:
python Scripts/approve_plan.py --plan edit_plan.json
# Only after typing APPROVE:
python Scripts/render_reel.py --plan edit_plan.json --output Output/Videos/reel-001.mp4
```
`prepare_reel.py` detects speech language automatically, creates transcript JSON/TXT/SRT, drafts a transcript-led edit, and aligns captions to the assembled timeline. It processes the first video in Raw; use `--file "Raw/filename.mp4"` to choose one.

## Deliverable
One 1080x1920, 9:16, 30fps MP4 (H.264/AAC) suitable as a master for Shorts and Reels. Review each platform's cover crop, safe areas and audio rights separately. Publishing is manual.

## Automation boundary
Automated: file scan, metadata, frame sampling, speech transcription, initial cut selection, subtitle timing, render and report.
Claude-assisted: story refinement, reference style interpretation, caption review.
Human gate: edit plan must be explicitly approved before rendering. No source deletion, account access, upload or publishing.
