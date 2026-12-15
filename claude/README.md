# Vocula

The sound for the video your agent is building. Ask for a voiceover, narration fitted to a finished cut,
or a whole soundtrack with voices, sound effects and music together, and it comes back as finished files
with word timings, captions and placement. Nothing to edit afterwards, and the creator stays in charge:
every job is a piece in their Vocula account, where any word can be changed and any line taken again.

## What it adds

Six skills, loaded by the agent when the task calls for them:

| Skill | For |
| --- | --- |
| `vocula` | what Vocula does, the four rules, which skill to load |
| `vocula-voiceover` | lines in, one audio file a line out, with words, captions and placement |
| `vocula-voice-the-video` | narration fitted to a finished cut or to raw clips |
| `vocula-soundtrack` | voices, sound effects and music in one finished recording |
| `vocula-voices` | choosing a voice, or the creator's own voice with their consent |
| `vocula-walls` | what to tell the creator at sign-in, at the end of their minutes, or on a failure |

## How it works

The skills drive the `vocula` command line tool, which talks only to `https://vocula.ai`. Browsing voices
and pricing a job need no account. The first command that makes audio answers with a link; the creator
opens it and connects the agent to their Vocula account, and the same command runs again. Audio uses the
minutes of that account, and the agent says what a job needs before it is made.

## Links

- For agents: https://vocula.ai/agents.md
- Privacy: https://vocula.ai/privacy
- Terms: https://vocula.ai/terms
- Questions: contact@vocula.ai

MIT licence.
