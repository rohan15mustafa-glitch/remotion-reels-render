import React from "react";
import { Audio, Video } from "@remotion/media";
import { createTikTokStyleCaptions, type Caption } from "@remotion/captions";
import { AbsoluteFill, CalculateMetadataFunction, Sequence, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { Flash } from "./BRoll";
import { CaptionPage } from "./Part1";
import {
  C,
  type Enter,
  GlitchBars,
  SceneReal,
  SceneRoom,
  SceneScreen,
  SceneSimulation,
  ScenePhone,
  SceneSounds,
  SceneWorld,
  Shot,
} from "./Scenes2D";

// Test: 3 clips jod kar — 1.9s face, phir har line par 2D scene + motion graphics + transitions.
export type Test3Props = { captions?: Caption[] };

export const calculateTest3Metadata: CalculateMetadataFunction<Test3Props> = async ({ props }) => {
  const data = await fetch(staticFile("a-roll/test3.captions.json")).then((r) => r.json());
  return {
    fps: data.fps,
    width: data.width,
    height: data.height,
    durationInFrames: Math.ceil((data.durationMs / 1000) * data.fps),
    props: { ...props, captions: data.captions },
  };
};

type Shot2D = { at: number; end: number; enter: Enter; el: React.ReactNode; sfx: string; flash?: boolean; glitch?: boolean };
// times (sec) speech segments ke mutabiq: 0.64 screen, 3.06 kamra, 7.01 phone, 8.43 yaqeen, 11.56 lekin, 13.03 duniya
const SHOTS: Shot2D[] = [
  { at: 1.85, end: 3.55, enter: "zoomblur", el: <SceneScreen />, sfx: "sfx-library/whoosh/fast-whoosh-transition" },
  { at: 3.4, end: 5.3, enter: "whip", el: <SceneRoom />, sfx: "sfx-library/whoosh/fast-small-sweep" },
  { at: 5.15, end: 7.1, enter: "iris", el: <SceneSounds />, sfx: "sfx-library/whoosh/air-woosh", flash: true },
  { at: 6.95, end: 8.55, enter: "slide", el: <ScenePhone />, sfx: "sfx-library/slide/tech-transition-slide" },
  { at: 8.4, end: 11.65, enter: "flash", el: <SceneReal />, sfx: "sfx-library/whoosh/explainer-pop-whoosh", flash: true },
  { at: 13.0, end: 15.65, enter: "zoomblur", el: <SceneWorld />, sfx: "sfx-library/whoosh/tunnel-reverb-woosh", flash: true },
  { at: 15.5, end: 18.9, enter: "glitch", el: <SceneSimulation />, sfx: "sfx-library/glitch/digital-glitch-break", glitch: true },
];

const SFX: { at: number; file: string; vol: number }[] = [
  { at: 0.05, file: "pop/dry-pop-up", vol: 0.5 }, // SOCHO pop
  { at: 7.1, file: "typing/smartphone-typing", vol: 0.5 },
  { at: 7.3, file: "pop/bubble-pop-alert", vol: 0.35 },
  { at: 7.6, file: "pop/bubble-pop-alert", vol: 0.35 },
  { at: 8.75, file: "correct/correct-answer-tone", vol: 0.45 },
  { at: 10.85, file: "glitch/small-electric-glitch", vol: 0.5 }, // cracks
  { at: 11.65, file: "typing/old-typewriter", vol: 0.45 },
  { at: 12.0, file: "riser/drama-riser", vol: 0.45 },
  { at: 17.8, file: "impact/big-cinematic-impact", vol: 0.7 },
];

// "LEKIN AGAR..." — face circle mein, side par typewriter
const LekinOverlay: React.FC = () => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const txt = "LEKIN\nAGAR...";
  const n = Math.min(txt.length, Math.floor(f / 2));
  const r = interpolate(f, [0, 6], [700, 175], { extrapolateRight: "clamp" });
  const out = interpolate(f, [durationInFrames - 4, durationInFrames], [1, 0], { extrapolateLeft: "clamp" });
  return (
    <AbsoluteFill style={{ opacity: out }}>
      <AbsoluteFill style={{ background: `radial-gradient(circle ${r}px at 610px 245px, transparent 97%, #120E1C 100%)` }} />
      <svg viewBox="0 0 1280 720" style={{ position: "absolute", inset: 0 }}>
        <circle cx={610} cy={245} r={r + 4} fill="none" stroke={C.mustard} strokeWidth={10} />
        <circle cx={610} cy={245} r={r + 16} fill="none" stroke={C.mustard} strokeWidth={3} strokeDasharray="12 14" transform={`rotate(${f * 3},610,245)`} />
      </svg>
      <div
        style={{
          position: "absolute",
          left: 840,
          top: 150,
          whiteSpace: "pre",
          fontFamily: "Arial Black, Arial, sans-serif",
          fontSize: 92,
          lineHeight: 1.05,
          color: "white",
        }}
      >
        {txt.slice(0, n)}
        <span style={{ opacity: f % 8 < 4 ? 1 : 0, color: "#FF4D4D" }}>|</span>
      </div>
      <div style={{ position: "absolute", left: 845, top: 360, height: 10, width: interpolate(f, [10, 22], [0, 330], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }), background: "#FF4D4D" }} />
    </AbsoluteFill>
  );
};

const keywords = [
  { word: "socho", color: "#FFD400" },
  { word: "screen", color: "#4DD0FF" },
  { word: "kamra", color: "#4DD0FF" },
  { word: "awaazein", color: "#4DD0FF" },
  { word: "phone", color: "#4DD0FF" },
  { word: "haqeeqat", color: "#3DFF8A" },
  { word: "lekin", color: "#FF4D4D" },
  { word: "duniya", color: "#4DD0FF" },
  { word: "advanced", color: "#FFD400" },
  { word: "computer", color: "#FFD400" },
  { word: "simulation", color: "#FFD400" },
];

export const Test3: React.FC<Test3Props> = ({ captions = [] }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const s = (x: number) => Math.round(x * fps);
  // Face: shuru mein halka push-in, "lekin" par punch
  const zoom = t < 2 ? 1 + t * 0.05 : 1.08 + Math.max(0, Math.min(1, (t - 11.56) / 0.35)) * 0.06;
  const { pages } = createTikTokStyleCaptions({ captions, combineTokensWithinMilliseconds: 900 });
  const musicVol = (f: number) => {
    const ts = f / fps;
    return 0.42 * Math.min(1, ts / 0.6) * (ts > 18.6 ? Math.max(0, 1 - (ts - 18.6) / 0.4) : 1);
  };
  return (
    <AbsoluteFill style={{ backgroundColor: "black" }}>
      <AbsoluteFill style={{ transform: `scale(${zoom})`, transformOrigin: "48% 35%" }}>
        <Video src={staticFile("a-roll/test3.mp4")} muted style={{ width: "100%", height: "100%", objectFit: "cover", filter: "contrast(1.06) saturate(1.05)" }} />
      </AbsoluteFill>
      <Audio src={staticFile("a-roll/test3.vocals.wav")} />
      <Audio src={staticFile("music/mixkit/curiosity-staring-at-night-sky.mp3")} volume={(f) => musicVol(f) * (f / fps < 11.0 ? 1 : Math.max(0, 1 - (f / fps - 11.0) / 0.6))} />
      <Sequence from={s(12.9)}>
        <Audio src={staticFile("music/mixkit/dark-vampires-in-the-city.mp3")} volume={(f) => 0.42 * Math.min(1, f / (0.5 * fps))} />
      </Sequence>
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at center, rgba(0,0,0,0) 60%, rgba(0,0,0,0.5) 100%)" }} />

      {/* SOCHO pop on face */}
      <Sequence from={0} durationInFrames={s(1.8)}>
        <SochoPop />
      </Sequence>

      {SHOTS.map((sh, i) => (
        <React.Fragment key={i}>
          <Sequence from={s(sh.at)} durationInFrames={s(sh.end - sh.at)}>
            <Shot enter={sh.enter}>{sh.el}</Shot>
          </Sequence>
          {sh.flash ? (
            <Sequence from={Math.max(0, s(sh.at) - 3)} durationInFrames={10}>
              <Flash />
            </Sequence>
          ) : null}
          {sh.glitch ? (
            <Sequence from={s(sh.at) - 2} durationInFrames={7}>
              <GlitchBars />
            </Sequence>
          ) : null}
        </React.Fragment>
      ))}

      {/* Lekin agar... (face circle) */}
      <Sequence from={s(11.6)} durationInFrames={s(13.05 - 11.6)}>
        <LekinOverlay />
      </Sequence>
      <Sequence from={s(11.58)} durationInFrames={7}>
        <GlitchBars />
      </Sequence>
      <Sequence from={s(12.95)} durationInFrames={10}>
        <Flash />
      </Sequence>

      {SFX.map((x, i) => (
        <Sequence key={`sfx${i}`} from={s(x.at)} durationInFrames={s(3)}>
          <Audio src={staticFile(`sfx-library/${x.file}.mp3`)} volume={x.vol} />
        </Sequence>
      ))}

      {pages.map((p, i) => {
        const next = pages[i + 1]?.startMs ?? p.startMs + p.durationMs;
        const end = Math.min(next, p.startMs + p.durationMs + 400);
        return (
          <Sequence key={`cap${i}`} from={Math.round((p.startMs / 1000) * fps)} durationInFrames={Math.max(1, Math.round(((end - p.startMs) / 1000) * fps))}>
            <CaptionPage tokens={p.tokens} keywords={keywords} />
          </Sequence>
        );
      })}
    </AbsoluteFill>
  );
};

const SochoPop: React.FC = () => {
  const f = useCurrentFrame();
  const sc = interpolate(f, [0, 5, 9], [0.3, 1.15, 1], { extrapolateRight: "clamp" });
  return (
    <AbsoluteFill style={{ justifyContent: "center", alignItems: "flex-start", paddingLeft: 80 }}>
      <div
        style={{
          transform: `scale(${sc}) rotate(-4deg)`,
          background: C.mustard,
          border: `5px solid ${C.out}`,
          borderRadius: 12,
          padding: "6px 26px",
          fontFamily: "Arial Black, Arial, sans-serif",
          fontSize: 64,
          color: C.out,
          boxShadow: "0 8px 0 rgba(0,0,0,0.4)",
        }}
      >
        SOCHO 🤔
      </div>
    </AbsoluteFill>
  );
};
