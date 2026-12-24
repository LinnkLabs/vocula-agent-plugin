"""Prepare one approved line in project time. No network or media edits."""
import argparse
import json
import math
from pathlib import Path
import shutil
import wave


def stamp(t):
    seconds, ms = divmod(round(1000 * t), 1000)
    minutes, s = divmod(seconds, 60)
    hours, m = divmod(minutes, 60)
    return f"{hours:02}:{m:02}:{s:02},{ms:03}"


def prepare(root, line_id, start, end, script, output):
    if not (math.isfinite(start) and math.isfinite(end) and 0 <= start < end):
        raise ValueError("Expected a positive gap on the project clock")
    lines = json.loads((root / 'words.json').read_text(encoding='utf-8'))['lines']
    matches = [row for row in lines if row['id'] == line_id]
    if len(matches) != 1:
        raise ValueError("Expected one matching take in words.json")
    line = matches[0]
    audio = (root / line['file']).resolve()
    if root.resolve() not in audio.parents or audio.suffix.lower() != '.wav':
        raise ValueError("WAV must be inside the take folder")
    with wave.open(str(audio), 'rb') as src:
        frames = src.getnframes()
        duration = frames / src.getframerate()
        if frames <= 0 or len(src.readframes(frames)) != frames * src.getsampwidth() * src.getnchannels():
            raise ValueError("Missing or truncated audio")
    if not abs(duration - float(line['duration_s'])) < .025:
        raise ValueError("WAV and timing metadata disagree")
    if start + duration > end + 1e-8:
        raise ValueError(f"Take exceeds the gap by {duration - (end-start):.3f} s. Keep the original.")
    words = line['words']
    if not words:
        raise ValueError("Missing word timing")
    prev = 0
    for word in words:
        if not (prev <= word['start'] <= word['end'] <= duration + .025):
            raise ValueError("Invalid word timing")
        prev = word['start']
    text = ' '.join(script.read_text(encoding='utf-8').split())
    if not text or '-->' in text:
        raise ValueError("Provide one approved line of caption text")
    # Preserve approved spelling even when the recognition model expands an ID.
    at = start + words[0]['start']
    until = min(start + duration, start + words[-1]['end'])
    if until <= at:
        raise ValueError("Caption window is empty")
    cue = f"1\n{stamp(at)} --> {stamp(until)}\n{text}\n"
    placement = dict(id=line_id, file='take.wav', start_s=start, duration_s=round(duration, 6),
                     end_s=round(start + duration, 6), next_cut_s=end,
                     spare_s=round(end - start - duration, 6), captions_clock='project')
    output.mkdir(mode=0o700)
    shutil.copyfile(audio, output / 'take.wav')
    (output / 'captions.srt').write_text(cue, encoding='utf-8')
    (output / 'placement.json').write_text(json.dumps(placement,indent=2)+'\n',encoding='utf-8')
    return placement


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for name, kind in [('root',Path),('line_id',str),('start',float),('end',float),('script',Path),('output',Path)]:
        parser.add_argument(name, type=kind)
    try:
        print(json.dumps(prepare(**vars(parser.parse_args()))))
    except (OSError, ValueError, KeyError, TypeError, wave.Error, EOFError) as exc:
        parser.error(str(exc))
