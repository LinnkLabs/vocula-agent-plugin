# Vocula for coding agents

The next shot starts at 12 seconds. Your corrected line has to start at 6.6. [Try the edit with the original video, WAV and captions](https://vocula.ai/replace-voiceover-chatcut). Our recording lasted 4.937 seconds and left 0.463 seconds to spare.

[Replace one line](claude/skills/vocula-scene-retake/SKILL.md) in a fixed gap. Ask for a quote before recording. The skill checks the downloaded WAV and returns project-time captions and a placement file. You or your editor place the clip. Keep the rest of the timeline intact.

## Connect to the hosted server

Use `https://mcp.vocula.ai/mcp` in a compatible remote MCP client and sign in through the browser. [Registry entry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.LinnkLabs%2Fvocula/versions/latest) · [Assistant guide](https://vocula.ai/agents.md)

## Install

Claude Code:

```
claude plugin marketplace add LinnkLabs/vocula-agent-plugin
claude plugin install vocula@vocula
```

Any agent (Codex, Cursor, …):

```
npx skills add LinnkLabs/vocula-agent-plugin --skill vocula-scene-retake
```

No API key to paste. The first generating command answers with a link to connect the agent to a Vocula
account; browsing voices and pricing a job need no account at all. The CLI the skills drive is
`npx vocula@latest`. Plain-text description for agents: https://vocula.ai/agents.md

## Try one edit

[Replace a voiceover line in ChatCut](examples/chatcut-retake/README.md) without moving the next shot.
Practice with a 17.8-second video, a replacement WAV, timed captions and the finished export.

[Run the same edit in HyperFrames or Remotion](examples/fixed-cut/README.md). The project includes frame numbers, caption timing and a local practice workflow.

[Watch the ChatCut walkthrough](https://youtu.be/6LQgFZk9U4c) · [Read the Remotion tutorial](https://dev.to/linnk_builder/how-to-keep-a-66-second-voiceover-cue-from-slipping-to-132-seconds-in-remotion-oj)

[Download the walkthrough, English captions and practice ZIP](https://github.com/LinnkLabs/vocula-agent-plugin/releases/tag/v0.1.3). To check the timing yourself, listen at 6.6 seconds and again at the cut at 12 seconds.

## Skills

| Skill | For |
| --- | --- |
| `vocula` | what Vocula does, the four rules, which skill to load, the mixed project |
| `vocula-scene-retake` | replace one line and check its length against the next shot |
| `vocula-voiceover` | lines in → per-line WAVs, words, captions, placement out; HyperFrames and Remotion steps |
| `vocula-voice-the-video` | a finished cut or raw clips in → narration fitted to the picture, on its clock, with markers |
| `vocula-soundtrack` | voices, sound effects and music in one finished recording |
| `vocula-voices` | choosing a voice, the creator's own voice from a clip, consent |
| `vocula-walls` | sign-in and minutes walls, failures, what to tell the user |

## Layout

`.claude-plugin/marketplace.json` names the marketplace (`vocula`) and its one plugin (`vocula`, source
`./claude`); `claude/.claude-plugin/plugin.json` is the plugin; `claude/skills/*/SKILL.md` are the skills,
which `npx skills add` picks up as they are. `cli/` is the source of the `vocula` package on npm: one file,
no dependencies, Node 18+.

MIT licensed. Issues: https://github.com/LinnkLabs/vocula-agent-plugin/issues
