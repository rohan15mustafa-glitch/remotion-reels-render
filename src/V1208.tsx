import React from "react";
import { Audio, Video } from "@remotion/media";
import { createTikTokStyleCaptions, type Caption } from "@remotion/captions";
import { AbsoluteFill, CalculateMetadataFunction, Freeze, Sequence, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import plan from "./v1208Plan.json";
import { Flash } from "./BRoll";
import { CaptionPage, KeywordPop } from "./Part1";
import { Shot, type Enter, C } from "./Scenes2D";
import { StoryScene, type StorySpec } from "./Story";
import { AstroScene, type AstroSpec } from "./Astro";
import { BarChart, BigStat, ChapterCard, HighlightQuote, LowerThird, Paper, Timeline, Versus } from "./DocKit";

// "Agar chaand gir jaye?" (1208.mp4) — approved pattern: silence + retake cut, saaf awaaz,
// Roman Urdu captions, 2D characters jo script ka kaam karte hain, docs graphics, mood music, kam SFX.
// Plan: v1208_plan.py -> src/v1208Plan.json
export type V1208Props = { captions?: Caption[] };

export const calculateV1208Metadata: CalculateMetadataFunction<V1208Props> = async ({ props }) => {
  const data = await fetch(staticFile("a-roll/v1208.captions.json")).then((r) => r.json());
  return {
    fps: 30,
    width: data.width,
    height: data.height,
    durationInFrames: Math.floor((data.durationMs / 1000) * 30),
    props: { ...props, captions: data.captions },
  };
};

type Cut = {
  atSec: number;
  durSec: number;
  type: "story" | "astro" | "doc";
  spec?: unknown;
  kind?: string;
  props?: Record<string, unknown>;
  lower?: { name: string; role: string; year?: string };
};

const BoxHold: React.FC = () => (
  <g transform="translate(-30,-10)" stroke={C.out} strokeWidth={4}>
    <rect x={0} y={0} width={60} height={40} fill="#B9B4A8" />
    {[0, 1, 2].map((i) => (
      <rect key={i} x={6 + i * 17} y={8} width={14} height={24} fill="#BFE6FF" strokeWidth={2} />
    ))}
  </g>
);

const fixStory = (s: StorySpec): StorySpec => ({
  ...s,
  actors: (s.actors ?? []).map((a) => {
    const h = a.hold as unknown as { box?: boolean } | undefined;
    return h && typeof h === "object" && "box" in h ? { ...a, hold: <BoxHold /> } : a;
  }),
});

const DocCut: React.FC<{ kind: string; p: Record<string, unknown> }> = ({ kind, p }) => {
  const P = p as never;
  if (kind === "bigstat")
    return (
      <Paper>
        <BigStat {...(P as React.ComponentProps<typeof BigStat>)} />
      </Paper>
    );
  if (kind === "versus") return <Versus {...(P as React.ComponentProps<typeof Versus>)} />;
  if (kind === "timeline") return <Timeline {...(P as React.ComponentProps<typeof Timeline>)} />;
  if (kind === "bar") return <BarChart {...(P as React.ComponentProps<typeof BarChart>)} />;
  if (kind === "quote") return <HighlightQuote {...(P as React.ComponentProps<typeof HighlightQuote>)} />;
  if (kind === "chapter") return <ChapterCard {...(P as React.ComponentProps<typeof ChapterCard>)} />;
  return null;
};

const ENTERS: Enter[] = ["zoomblur", "whip", "iris", "slide", "flash", "zoomblur", "whip"];

const keywords = [
  { word: "chaand", color: "#FFD400" },
  { word: "zameen", color: "#4DD0FF" },
  { word: "samandar", color: "#4DD0FF" },
  { word: "orbit", color: "#FFD400" },
  { word: "tide", color: "#4DD0FF" },
  { word: "tides", color: "#4DD0FF" },
  { word: "nasa", color: "#FFD400" },
  { word: "2030", color: "#FF4D4D" },
  { word: "2030s", color: "#FF4D4D" },
  { word: "sailaab", color: "#FF4D4D" },
  { word: "tsunami", color: "#FF4D4D" },
  { word: "khatra", color: "#FF4D4D" },
  { word: "khatarnak", color: "#FF4D4D" },
  { word: "floods", color: "#FF4D4D" },
  { word: "tabahi", color: "#FF4D4D" },
  { word: "nahi", color: "#FF8A3D" },
  { word: "jhool", color: "#FFD400" },
  { word: "tayyari", color: "#3DFF8A" },
  { word: "apollo", color: "#FFD400" },
  { word: "laser", color: "#3DFF8A" },
  { word: "gravity", color: "#FFD400" },
];

export const V1208: React.FC<V1208Props> = ({ captions = [] }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const t = frame / fps;
  const s = (x: number) => Math.round(x * fps);
  const cuts = plan.cuts as Cut[];

  // smooth punch-in (1.0 <-> 1.1) har ~5s par, halki drift
  const pi = plan.punchIns;
  const idx = pi.filter((p) => p <= t).length;
  const z = (i: number) => (i % 2 === 1 ? 1.07 : 1.0);
  const since = idx > 0 ? t - pi[idx - 1] : t;
  const e = 1 - Math.pow(1 - Math.min(1, since / 0.45), 3);
  const zoom = z(idx - 1) + (z(idx) - z(idx - 1)) * e + Math.min(since, 8) * 0.0025;
  const { pages } = createTikTokStyleCaptions({ captions, combineTokensWithinMilliseconds: 900 });

  // music: mood sections, crossfade 1.2s, awaaz ke neeche (ducking), pauses mein thoda upar
  const speaking = (sec: number) => captions.some((c) => c.startMs / 1000 - 0.15 <= sec && sec <= c.endMs / 1000 + 0.25);
  const music = plan.music;
  return (
    <AbsoluteFill style={{ backgroundColor: "black" }}>
      <AbsoluteFill style={{ transform: `translateX(${Math.sin(t / 3) * 5}px) scale(${zoom})`, transformOrigin: "50% 12%" }}>
        <Video src={staticFile("a-roll/v1208.mp4")} muted style={{ width: "100%", height: "100%", objectFit: "cover", filter: "contrast(1.07) saturate(0.95) brightness(0.98)" }} />
      </AbsoluteFill>
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at center, rgba(0,0,0,0) 55%, rgba(0,0,0,0.5) 100%)" }} />
      <Audio src={staticFile("a-roll/v1208.vocals.wav")} />

      {music.map((m, i) => {
        const from = s(m.atSec);
        const to = i + 1 < music.length ? s(music[i + 1].atSec) + s(1.2) : durationInFrames;
        const len = to - from;
        return (
          <Sequence key={`m${i}`} from={from} durationInFrames={len}>
            <Audio
              src={staticFile(m.file)}
              loop
              volume={(f) => {
                const fadeIn = Math.min(1, f / (1.2 * fps));
                const fadeOut = Math.min(1, (len - f) / (1.2 * fps));
                const duck = speaking((from + f) / fps) ? 0.13 : 0.24;
                return duck * fadeIn * Math.max(0, fadeOut);
              }}
            />
          </Sequence>
        );
      })}

      {cuts.map((c, i) => {
        const from = s(c.atSec);
        const dur = s(c.durSec);
        const enter = ENTERS[i % ENTERS.length];
        return (
          <React.Fragment key={`c${i}`}>
            <Sequence from={from} durationInFrames={dur}>
              <Shot enter={enter}>
                {c.type === "story" ? <StoryScene spec={fixStory(c.spec as StorySpec)} /> : null}
                {c.type === "astro" ? <AstroScene spec={c.spec as AstroSpec} /> : null}
                {c.type === "doc" ? <DocCut kind={c.kind!} p={c.props ?? {}} /> : null}
                {c.lower ? (
                  <Sequence from={6}>
                    <LowerThird name={c.lower.name} role={c.lower.role} year={c.lower.year || undefined} />
                  </Sequence>
                ) : null}
                <OutFade dur={dur} />
              </Shot>
            </Sequence>
            {enter === "flash" || i % 4 === 0 ? (
              <Sequence from={Math.max(0, from - 3)} durationInFrames={10}>
                <Flash />
              </Sequence>
            ) : null}
          </React.Fragment>
        );
      })}

      {plan.pops.map((p, i) => (
        <Sequence key={`pop${i}`} from={s(p.atSec)} durationInFrames={s(p.durSec)}>
          <KeywordPop text={p.text} />
        </Sequence>
      ))}

      {plan.sfx.map((x, i) => (
        <Sequence key={`sfx${i}`} from={s(x.atSec)} durationInFrames={s(4)}>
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

// Contact sheet: har frame = ek cutaway ka beech wala frame (check ke liye)
export const V1208Sheet: React.FC = () => {
  const f = useCurrentFrame();
  const c = (plan.cuts as Cut[])[f];
  if (!c) return null;
  const mid = Math.round(c.durSec * 15);
  return (
    <Freeze frame={mid}>
      <AbsoluteFill>
        {c.type === "story" ? <StoryScene spec={fixStory(c.spec as StorySpec)} /> : null}
        {c.type === "astro" ? <AstroScene spec={c.spec as AstroSpec} /> : null}
        {c.type === "doc" ? <DocCut kind={c.kind!} p={c.props ?? {}} /> : null}
        {c.lower ? <LowerThird name={c.lower.name} role={c.lower.role} year={c.lower.year || undefined} /> : null}
        <div style={{ position: "absolute", left: 10, bottom: 10, background: "black", color: "white", fontSize: 40, padding: 6 }}>{f}</div>
      </AbsoluteFill>
    </Freeze>
  );
};

// cutaway ke aakhri 5 frames mein halka fade (speaker par smooth wapsi)
const OutFade: React.FC<{ dur: number }> = ({ dur }) => {
  const f = useCurrentFrame();
  const o = interpolate(f, [dur - 5, dur], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return o > 0 ? <AbsoluteFill style={{ background: "white", opacity: o * 0.25 }} /> : null;
};
