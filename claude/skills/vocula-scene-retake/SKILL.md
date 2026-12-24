---
name: vocula-scene-retake
description: Generate a replacement stock-voice WAV with word timings and project-clock captions for one fixed video scene. Use when a corrected narration line must fit without moving adjacent scenes. Skip subtitle-only editing, requests for voice cloning and general advice.
---

# Replace one spoken line

Confirm the revised script, voice and scene start and end in seconds. Use an existing take if available. Never upload the video for a line replacement. When the original speech is mixed into music, get the isolated track before editing.

**Connected Vocula.** Browse `vocula_voices`, request `vocula_quote` with the script and max_s equal to the available gap. Wait for explicit approval of the estimated usage, line and voice before `vocula_record`. If the quote expires, get a new estimate. Keep the job ID and use `vocula_status` and `vocula_result`. Download WAV and timing files before links expire. Never repost a timed-out recording.

**Terminal fallback.** Use Node 18+ and Python 3. Example lines.json for a 5.4 s gap follows. Only send text the user has authorized for Vocula. Inspect the quote before the recording command. Run recording only once after approval. On a wall stop, even if the process exits 0. Use the returned account pairing flow as needed. Never paste credentials in chat.

```json
[{"id":"correction","who":"dacey-en-us","text":"The ferry leaves at nine.","max_s":5.4}]
```

```sh
npx -y vocula@0.1.1 quote --lines lines.json
# Only after explicit recording approval
npx -y vocula@0.1.1 voiceover --lines lines.json --voice dacey-en-us --for nle --no-wait
# Retrieve an existing job without recording again
npx -y vocula@0.1.1 status JOB_ID --wait --out ./take
```

For downloaded files, put the approved caption text in a UTF-8 file. From this skill folder run:
```sh
python3 scripts/retake.py ./take correction 6.6 12 ./approved.txt ./ready
```
Deliver the WAV, SRT and placement file. The SRT already includes the scene offset. Never offset again. If the line overruns, retain the old edit and propose shorter wording. Check names, labels, timing and both cuts. Only claim an applied edit after inspecting the actual timeline or export.
