import React from "react";
import { Audio, Video } from "@remotion/media";
import { Cutaway, Flash, type BRollSpec } from "./BRoll";
import { createTikTokStyleCaptions, type Caption } from "@remotion/captions";
import {
  AbsoluteFill,
  CalculateMetadataFunction,
  Sequence,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";

// "Part no 1" — documentary style (analysis/STYLE.md): punch-in cuts, dark grade,
// keyword pops in a blue box, Roman Urdu captions at the bottom. Same size as the clip.
export type Part1Props = {
  video: string;
  captionsFile: string;
  // Sentence starts (sec): har sentence par zoom badalta hai (do-camera feel)
  punchIns: number[];
  // Keyword pops: kis second par, kya text
  pops: { atSec: number; durSec: number; text: string }[];
  // Captions mein in words ko rang do
  keywords: { word: string; color: string }[];
  // Saaf awaaz (purana music hata kar) — diya ho to video ki apni audio mute
  voice?: string;
  // Naya background music (loop hota hai)
  music?: string;
  musicVolume?: number;
  // 2D animated cutaways (BRoll.tsx)
  broll?: BRollSpec[];
  captions?: Caption[];
};

export const part1Defaults: Part1Props = {
  video: "a-roll/part1-30s.mp4",
  captionsFile: "a-roll/part1-30s.captions.json",
  punchIns: [1.25, 4.1, 8.26, 9.76, 12.96, 14.69, 20.51, 22.47, 28.8],
  pops: [
    { atSec: 11.4, durSec: 1.6, text: "HAQEEQAT?" },
    { atSec: 17.2, durSec: 2.0, text: "ADVANCED COMPUTER" },
    { atSec: 19.2, durSec: 1.6, text: "SIMULATION" },
    { atSec: 26.0, durSec: 2.0, text: "EK SYSTEM?" },
  ],
  keywords: [
    { word: "simulation", color: "#FFD400" },
    { word: "computer", color: "#FFD400" },
    { word: "advanced", color: "#FFD400" },
    { word: "haqeeqat", color: "#FF4D4D" },
    { word: "system", color: "#FFD400" },
    { word: "duniya", color: "#4DD0FF" },
  ],
};

export const calculatePart1Metadata: CalculateMetadataFunction<Part1Props> = async ({ props }) => {
  const data = await fetch(staticFile(props.captionsFile)).then((r) => r.json());
  const fps = data.fps ?? 30;
  return {
    fps,
    width: data.width,
    height: data.height,
    durationInFrames: Math.ceil((data.durationMs / 1000) * fps),
    props: { ...props, captions: data.captions as Caption[] },
  };
};

export const KeywordPop: React.FC<{ text: string }> = ({ text }) => {
  const frame = useCurrentFrame();
  const { fps, width } = useVideoConfig();
  const s = spring({ frame, fps, config: { damping: 13, stiffness: 180 } });
  const u = width / 1280;
  return (
    <AbsoluteFill style={{ justifyContent: "center", alignItems: "flex-start", padding: `0 ${70 * u}px ${40 * u}px` }}>
      <div
        style={{
          fontFamily: "Arial Black, Arial, sans-serif",
          fontSize: 54 * u,
          letterSpacing: 1,
          color: "white",
          background: "#1D4ED8",
          padding: `${8 * u}px ${22 * u}px`,
          borderRadius: 6 * u,
          boxShadow: "0 10px 30px rgba(0,0,0,0.45)",
          transform: `translateX(${(1 - s) * -120 * u}px) scale(${0.85 + s * 0.15})`,
          opacity: s,
        }}
      >
        {text}
      </div>
    </AbsoluteFill>
  );
};

export const CaptionPage: React.FC<{
  tokens: { text: string; fromMs: number; toMs: number }[];
  keywords: Part1Props["keywords"];
}> = ({ tokens, keywords }) => {
  const frame = useCurrentFrame();
  const { fps, width } = useVideoConfig();
  const u = width / 1280;
  const nowMs = (frame / fps) * 1000 + (tokens[0]?.fromMs ?? 0);
  const s = spring({ frame, fps, config: { damping: 16, stiffness: 220 } });
  return (
    <AbsoluteFill style={{ justifyContent: "flex-end", alignItems: "center", paddingBottom: 48 * u }}>
      <div
        style={{
          fontFamily: "Arial Black, Arial, sans-serif",
          fontSize: 44 * u,
          textAlign: "center",
          whiteSpace: "pre",
          WebkitTextStroke: `${7 * u}px black`,
          paintOrder: "stroke",
          transform: `translateY(${(1 - s) * 14 * u}px)`,
          opacity: s,
        }}
      >
        {tokens.map((t, i) => {
          const clean = t.text.trim().replace(/[.,!?…]/g, "").toLowerCase();
          const kw = keywords.find((k) => k.word === clean);
          const active = nowMs >= t.fromMs && nowMs < t.toMs;
          return (
            <span key={i} style={{ color: kw ? kw.color : active ? "#FFE680" : "white" }}>
              {t.text}
            </span>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

export const Part1: React.FC<Part1Props> = ({
  video,
  captions = [],
  punchIns,
  pops,
  keywords,
  voice,
  music,
  musicVolume = 0.12,
  broll = [],
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  // Smooth punch-in: sentence par zoom 1.0 ↔ 1.12 ~0.4s mein ease hota hai (jump nahi), saath halki drift
  const zoomAt = (i: number) => (i % 2 === 1 ? 1.12 : 1.0);
  const idx = punchIns.filter((p) => p <= t).length;
  const since = idx > 0 ? t - punchIns[idx - 1] : t;
  const e = Math.min(1, since / 0.4);
  const ease = 1 - Math.pow(1 - e, 3);
  const zoom = zoomAt(idx - 1) + (zoomAt(idx) - zoomAt(idx - 1)) * ease + Math.min(since, 8) * 0.004;
  const driftX = Math.sin(t / 3) * 6;
  const { pages } = createTikTokStyleCaptions({ captions, combineTokensWithinMilliseconds: 900 });

  return (
    <AbsoluteFill style={{ backgroundColor: "black" }}>
      <AbsoluteFill style={{ transform: `translateX(${driftX}px) scale(${zoom})`, transformOrigin: "50% 35%" }}>
        <Video
          src={staticFile(video)}
          muted={Boolean(voice)}
          style={{ width: "100%", height: "100%", objectFit: "cover", filter: "contrast(1.08) saturate(0.92) brightness(0.97)" }}
        />
      </AbsoluteFill>
      {voice ? <Audio src={staticFile(voice)} /> : null}
      {music ? (
        <Audio
          src={staticFile(music)}
          loop
          volume={(f) => musicVolume * Math.min(1, f / (2 * fps))}
        />
      ) : null}
      {/* Vignette */}
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at center, rgba(0,0,0,0) 55%, rgba(0,0,0,0.55) 100%)" }} />
      {broll.map((b, i) => {
        const from = Math.round(b.atSec * fps);
        const dur = Math.round(b.durSec * fps);
        return (
          <React.Fragment key={`br${i}`}>
            <Sequence from={from} durationInFrames={dur}>
              <Cutaway spec={b} />
            </Sequence>
            <Sequence from={Math.max(0, from - 3)} durationInFrames={12}>
              <Flash />
            </Sequence>
            <Sequence from={from + dur - 5} durationInFrames={12}>
              <Flash />
            </Sequence>
          </React.Fragment>
        );
      })}
      {pops.map((p, i) => (
        <Sequence key={`pop${i}`} from={Math.round(p.atSec * fps)} durationInFrames={Math.round(p.durSec * fps)}>
          <KeywordPop text={p.text} />
        </Sequence>
      ))}
      {pages.map((p, i) => {
        const next = pages[i + 1]?.startMs ?? p.startMs + p.durationMs;
        const end = Math.min(next, p.startMs + p.durationMs + 400);
        return (
          <Sequence
            key={`cap${i}`}
            from={Math.round((p.startMs / 1000) * fps)}
            durationInFrames={Math.max(1, Math.round(((end - p.startMs) / 1000) * fps))}
          >
            <CaptionPage tokens={p.tokens} keywords={keywords} />
          </Sequence>
        );
      })}
    </AbsoluteFill>
  );
};
