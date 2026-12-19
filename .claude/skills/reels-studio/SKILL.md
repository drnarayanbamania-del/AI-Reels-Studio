# Reels Studio orchestrator
Read STUDIO.md and style_sheet.md. This project uses local files, Hindi+English, and exports for Shorts/Reels.
1. Analyse References with Scripts/analyze_references.py.
2. Select a local source from Raw; if ambiguous, ask.
3. Run Scripts/prepare_reel.py with --file and --model tiny.
4. Inspect transcript JSON, edit_plan.json, edit_plan.srt and style guide.
5. Improve hook, story and cuts; preserve language as spoken; never invent claims.
6. Show timeline and caption caveats to user.
7. Keep approved=false. User must run approve_plan.py and type APPROVE.
8. Only then render. Never delete source files, upload or publish.
