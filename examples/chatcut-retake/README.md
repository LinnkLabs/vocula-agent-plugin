# How to replace a voiceover line in ChatCut without moving the next shot

You have a finished product demo. Someone spots a mistake in the middle, and the next shot starts in 5.4 seconds. You can keep the approved takes on either side. Record just the correction, then place the new WAV on its own audio track in ChatCut.

[Watch the 29-second walkthrough](https://youtu.be/6LQgFZk9U4c) · [Listen to the gap and the corrected line](https://vocula.ai/replace-voiceover-chatcut) · [Try the same edit in HyperFrames or Remotion](../fixed-cut/README.md)

[Download the practice files (ZIP, 2 MB)](https://raw.githubusercontent.com/LinnkLabs/vocula-agent-plugin/main/examples/chatcut-retake/exercise.zip)

The ZIP contains the original video with a silent gap, the Vocula recording, the real ChatCut export and its matching subtitles. You can try the edit without generating any audio.

![The practice drawing has two holes. The arrow marked A2 points to the hole on the right.](poster.jpg)

## Try the edit

1. **Keep the good takes.** Create a 30 fps project in ChatCut. Place `before.mp4` at the start of the timeline and leave its sound on. The middle scene is already silent. For your own project, mute only the old line. If the backing music shares that track, get separate music and voice tracks first.
2. **Place the correction.** Import `retake.wav` onto a separate audio track. In our test, ChatCut placed it at zero. Slide its left edge to **6 seconds and 18 frames** at 30 fps. That’s 6.6 seconds.
3. **Play across both cuts.** Start at 5.5 seconds. You should hear the previous line finish, then the correction once. The next shot should still begin at 12 seconds. If your new recording runs long, shorten the sentence and take it again.
4. **Read the subtitles.** Check names and short labels against your script. Automatic captions misheard “Linnk” and “A2” in our test. The eight cues in `after.srt` already use project time. Adding 6.6 seconds again would make them late.
5. **Compare the result.** Export at 30 fps. Play your version and `after.mp4` from the same spot. Turn on `after.srt` in a subtitle-capable player if you want to follow along.

## Record your own line

Use [Vocula’s voiceover editor](https://vocula.ai/ai-voice-over) or give your coding agent the line and the time available. Our example used a fictional inspection report.

> The drawing in the Linnk copy points to the hole on the right. It’s marked A2.

For the [voiceover skill](../../claude/skills/vocula-voiceover/SKILL.md), a single line can look like this.

```json
[
  {
    "id": "drawing",
    "text": "The drawing in the Linnk copy points to the hole on the right. It’s marked A2.",
    "max_s": 5.4
  }
]
```

Choose a stock voice, review the estimate and approve recording before using account minutes. Listen to the result and check its duration. A new take may differ from the one in the exercise. For fresh line-relative captions, add the scene start once.

## What we measured

| Check | Result |
| --- | --- |
| Available time | 6.6 to 12.0 seconds |
| Recording length | 4.937 seconds |
| Quiet time before the next shot | 0.463 seconds |
| Picture cuts in both versions | Frames 198 and 360 at 30 fps, counting from zero |
| Total picture length | 534 frames, or 17.8 seconds |

Vocula made this exercise with one English recording and a manual WAV import in the ChatCut web editor. We compared every exported frame with the three reference scenes and matched all three audio waveforms. The cuts stayed on the same frames and we found no timing shift. The export was scaled and compressed, so individual pixels changed.
