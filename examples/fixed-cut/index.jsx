import React from 'react';
import {AbsoluteFill, Audio, Composition, OffthreadVideo, Sequence, registerRoot, staticFile, useCurrentFrame} from 'remotion';
import cues from './cues.json';

const fps = 30;
const start = 198;
const next = 360;
const clipFrames = Math.ceil(4.937146 * fps);
if (start + clipFrames > next) throw new Error('The replacement crosses the cut');

function Edit() {
  const ms = useCurrentFrame() * 1000 / fps;
  const cue = cues.find(c => c.startMs <= ms && ms < c.endMs);
  return <AbsoluteFill style={{backgroundColor: '#0d3137'}}>
    <OffthreadVideo src={staticFile('before.mp4')} />
    <Sequence from={start} durationInFrames={clipFrames}>
      <Audio src={staticFile('retake.wav')} />
    </Sequence>
    {cue && <div style={{position:'absolute',bottom:58,left:0,right:0,textAlign:'center'}}>
      <span style={{font:'600 33px Arial, sans-serif',padding:'8px 18px',borderRadius:8,
        backgroundColor:'rgba(8,31,38,0.94)',color:'white'}}>{cue.text}</span>
    </div>}
  </AbsoluteFill>;
}
const Root = () => <Composition id="FixedCut" component={Edit} fps={fps}
  width={1280} height={720} durationInFrames={534} />;
registerRoot(Root);
