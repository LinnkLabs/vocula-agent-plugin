# Replace one voiceover line in HyperFrames or Remotion

The picture is approved. A line needs changing. Can you hear the correction without shifting the next shot or recording the other lines again?

This small Vocula example uses a 17.8-second fictional inspection report. The video already has the opening and closing narration. The middle is silent. You can run the example with the supplied WAV without a Vocula account or a new recording.

[Watch and hear the ChatCut edit](https://vocula.ai/replace-voiceover-chatcut) · [Download the same practice files](../chatcut-retake/exercise.zip)

[Download the walkthrough, English captions and practice ZIP](https://github.com/LinnkLabs/vocula-agent-plugin/releases/tag/v0.1.3). The walkthrough shows the manual ChatCut edit. The code below uses the same audio and picture.

## Try it with the existing take

Clone this repository and open `examples/fixed-cut`. Extract `before.mp4`, `retake.wav` and `after.srt` from the sibling ZIP into a fresh `public` directory.

```sh
unzip -n ../chatcut-retake/exercise.zip before.mp4 retake.wav after.srt -d public
```

### Remotion

[Follow the caption timing example on DEV](https://dev.to/linnk_builder/how-to-keep-a-66-second-voiceover-cue-from-slipping-to-132-seconds-in-remotion-oj). It explains why a cue placed at 6.6 seconds can slip past the cut when the sequence offset is applied twice.

With Node 22 and npm, run the following commands in this folder. The first installs the dependencies in the lockfile. Remotion may download its browser at render time.

```sh
npm ci
npm run render
```

Open `out/inspection.mp4`. [index.jsx](index.jsx) keeps the original soundtrack. A separate Sequence places the WAV at frame 198. The next shot begins at frame 360. At 30 fps the available gap is 162 frames. Our 4.937-second WAV needs 149 frames when rounded up, leaving 13 whole frames spare.

The replacement’s audio runs on its own clock. The [captions](cues.json) use the clock of the whole video. This distinction matters. Adding 198 frames a second time would put the first replacement caption at 13.2 seconds, after the cut. The supplied cues were checked against the wording in the final edit. They include the original first and last lines.

### HyperFrames

Open [index.html](index.html) as a HyperFrames composition. The example loads GSAP from jsDelivr. In the project folder run `npx hyperframes lint` and `npx hyperframes check` with your installed CLI. The video keeps its sound. The second audio track begins at 6.6 seconds. Use the SRT as a sidecar, with no extra offset. The HTML itself does not burn in captions.

## Record a different sentence

For an agent, ask “Quote one stock-voice take for the gap from 6.6 to 12 seconds. Wait until I approve. Give me the WAV, its measured duration and corrected project-time captions.” [Install the retake skill](../../claude/skills/vocula-scene-retake/SKILL.md).

For the CLI, save your approved line as `lines.json`. The quote sends the text to Vocula. Recording requires account access and may consume minutes.

```json
[{"id":"middle","who":"dacey-en-us","text":"The right-hand hole is marked A2.","max_s":5.4}]
```

```sh
npx -y vocula@0.1.1 quote --lines lines.json
```

Only after approving the estimate, run one recording. This command requests Remotion timing files. For HyperFrames use `--for hyperframes` instead.

```sh
npx -y vocula@0.1.1 voiceover --lines lines.json --voice dacey-en-us --for remotion --out take
```

Inspect the returned files. For a new WAV measure its duration, update the clip length and replace the middle captions. A one-line export may start at zero. Move relative timings to the project clock once. Leave project-time cues alone. Keep the original edit if the recording is longer than the gap. Never play two takes over one another.

## What we checked

We tested the existing WAV in a 534-frame Remotion export. The opening, replacement and closing audio aligned at 0, 6.6 and 12 seconds. The top 560 rows of each 720p frame matched the corresponding input scene after allowing for compression. We excluded the caption area. The HyperFrames project passed lint and browser checks. Its rendered output has not been evaluated here.

This example uses stock narration, synthetic documents and manual placement in ChatCut. It does not remove dialogue from a mixed soundtrack.
