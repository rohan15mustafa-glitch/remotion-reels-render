import React, { useEffect, useState } from "react";
import { geoMercator, geoPath } from "d3-geo";
import { feature } from "topojson-client";
import {
  AbsoluteFill,
  Audio,
  Freeze,
  Img,
  OffthreadVideo,
  Sequence,
  cancelRender,
  continueRender,
  delayRender,
  interpolate,
  random,
  spring,
  Easing,
  getInputProps,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import plan from "./v1226Plan.json";
import caps from "./v1226Caps.json";
import credits from "../public/v1226img/credits.json";

// v1226 — do hi jins kyun (72 clips) + Lemo beats, OUR_STYLE.md v3 "Side-Frame Doc" pattern (V1210 demo jaisa).
// Speaker ka background KABHI remove nahi hota. Plan: v1226_plan.py -> src/v1226Plan.json

export const V1226_FPS = 30;
export const V1226_DUR = Math.round(plan.dur * V1226_FPS);
const W = 1280;
const H = 720;
const VID = "a-roll/v1226.mp4";
const S = (s: number) => Math.round(s * V1226_FPS);
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const ease = (x: number) => {
  const t = Math.min(1, Math.max(0, x));
  return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
};
const easeOut = (x: number) => 1 - Math.pow(1 - Math.min(1, Math.max(0, x)), 3);

// ---- THEMES: har video alag (user 2026-12-28). 0 = purana amber/teal. ----
const THEMES = [
  { name: "amber-teal", amber: "#FFB020", teal: "#19C3B3", navy: "14,26,43", char: "#101318", red: "#E0262F", ink: "#0b0b0a" },
  { name: "mint-gold", amber: "#2EE59D", teal: "#FFD447", navy: "6,30,22", char: "#06130E", red: "#FF3B5C", ink: "#04140d" },
  { name: "violet-cyan", amber: "#B388FF", teal: "#00E5FF", navy: "22,14,46", char: "#0F0A1F", red: "#FF3D71", ink: "#120826" },
  { name: "coral-sky", amber: "#FF7A59", teal: "#4FC3F7", navy: "14,24,40", char: "#0C1220", red: "#E0262F", ink: "#1a0a05" },
  { name: "magenta-lime", amber: "#FF4FD8", teal: "#C6FF00", navy: "30,10,36", char: "#160818", red: "#FF2E2E", ink: "#1f0219" },
  { name: "royal-sun", amber: "#FFC857", teal: "#4D7CFF", navy: "10,18,48", char: "#080D22", red: "#FF4545", ink: "#1a1200" },
  { name: "rose-sage", amber: "#F7A8B8", teal: "#9AE6B4", navy: "34,20,28", char: "#170D12", red: "#E5383B", ink: "#2a0d14" },
  { name: "lemon-red", amber: "#F9F871", teal: "#FF8C61", navy: "20,20,20", char: "#0D0D0D", red: "#FF3030", ink: "#141400" },
  { name: "copper-jade", amber: "#E07A5F", teal: "#81B29A", navy: "26,22,20", char: "#120F0D", red: "#D62828", ink: "#1f0c06" },
  { name: "ice-orange", amber: "#FF8A00", teal: "#9AD0FF", navy: "8,22,36", char: "#061018", red: "#FF2D55", ink: "#1a0d00" },
  { name: "moon-rose", amber: "#FFD84D", teal: "#FF6F91", navy: "30,18,14", char: "#140C09", red: "#FF3B1F", ink: "#1c1400" },
];
const THEME = THEMES[9]; // v1226: ice-orange (AI agents ka hamla)
const VSEED = 1226; // graphics variants ka seed
// v1226 NAYA DESIGN PACK: warm "moonlight print" — paper-cream cards, hard rose drop-shadow, vertical wipe entry, segment-pill chapter bar
const CREAM = "#F5EBDD";
const hexRGB = (h: string) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16)).join(",");
const AR = hexRGB(THEME.amber), TR = hexRGB(THEME.teal), NR = THEME.navy;
const P = {
  char: THEME.char,
  navy: `rgba(${NR},0.85)`,
  navySolid: `rgb(${NR})`,
  amber: THEME.amber,
  teal: THEME.teal,
  red: THEME.red,
  white: "#F4F4F2",
  ink: THEME.ink,
};
const FONT = "Bahnschrift, 'Arial Narrow', Arial, sans-serif";
const cond: React.CSSProperties = { fontFamily: FONT, fontStretch: "condensed", fontWeight: 700, letterSpacing: 0.5 };

type Word = { text: string; s: number; e: number };
type Ev = {
  at: number;
  dur: number;
  kind: string;
  text?: string;
  title?: string;
  sub?: string;
  lines?: string[];
  side?: "L" | "R";
  tone?: "amber" | "teal" | "red";
  value?: number;
  label?: string;
  by?: string;
  icon?: string;
  hi?: string;
  num?: string;
  place?: string;
  lon?: number;
  lat?: number;
  img?: string;
  imgs?: string[];
  cellsAt?: number[];
  from?: number;
  states?: [number, number, number][];
  vals?: string[];
  tags?: string[];
  speed?: number;
  n0?: number;
  n1?: number;
};
const EVENTS = plan.events as Ev[];
const AMBER_W = new Set((plan.amber as string[]).map((w) => w.toLowerCase()));
const RED_W = new Set((plan.red as string[]).map((w) => w.toLowerCase()));
const toneC = (t?: string) => (t === "red" ? P.red : t === "teal" ? P.teal : P.amber);

// ---------- speaker box engine ----------
type Box = { x: number; y: number; w: number; h: number; r: number; s: number; fx: number; fy: number; o: number; ring: number };
const FULL: Box = { x: 0, y: 0, w: W, h: H, r: 0, s: 1, fx: 640, fy: 360, o: 1, ring: 0 };
const LEFT: Box = { x: 40, y: 70, w: 500, h: 580, r: 24, s: 0.92, fx: 640, fy: 330, o: 1, ring: 0 };
const RIGHT: Box = { x: 740, y: 70, w: 500, h: 580, r: 24, s: 0.92, fx: 640, fy: 330, o: 1, ring: 0 };
const BUBBLE: Box = { x: 1010, y: 440, w: 230, h: 230, r: 115, s: 0.6, fx: 640, fy: 230, o: 1, ring: 1 };
const BUBBLE_L: Box = { ...BUBBLE, x: 40 };
const HIDE: Box = { ...FULL, o: 0 };
const BOXES: Record<string, Box> = { FULL, LEFT, RIGHT, BUBBLE, BUBBLE_L, HIDE };
const KEYS = (plan.keys as { at: number; box: string; morph: number }[]).map((k) => ({ ...k, b: BOXES[k.box] }));
const lerpBox = (a: Box, b: Box, k: number): Box => {
  const o = {} as Box;
  (Object.keys(a) as (keyof Box)[]).forEach((key) => (o[key] = a[key] + (b[key] - a[key]) * k));
  return o;
};
const boxAt = (t: number): Box => {
  let i = 0;
  while (i + 1 < KEYS.length && S(KEYS[i + 1].at) <= Math.round(t * V1226_FPS)) i++; // event wali hi frame rounding
  const cur = KEYS[i];
  if (i === 0 || cur.morph === 0) return cur.b;
  return lerpBox(KEYS[i - 1].b, cur.b, ease((t - cur.at) / cur.morph));
};

const PUNCH = plan.punch as number[];
const SpeakerVideo: React.FC<{ offset?: number }> = ({ offset = 0 }) => (
  <OffthreadVideo src={staticFile(VID)} muted trimBefore={offset || undefined} style={{ width: W, height: H }} />
);

const Speaker: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / V1226_FPS;
  const b = boxAt(t);
  if (b.o < 0.01) return null;
  void W;
  // har punch par halka zoom (1.0 <-> 1.07) + slow drift
  const idx = PUNCH.filter((p) => p <= t).length;
  const z = (i: number) => (i % 2 === 1 ? 1.04 : 1.0);
  const since = idx > 0 ? t - PUNCH[idx - 1] : t;
  const e = easeOut(since / 0.45);
  const zoom = 1; void z; void e; // v1226: chehre par zoom nahi (720p upscale = blur)
  const bubbleK = b.ring > 0.5 ? 1 : 0;
  const audioLevel = 0.5 + 0.5 * Math.abs(Math.sin(f / 3.1) * Math.sin(f / 7.3));
  const s = b.s * zoom;
  return (
    <div
      style={{
        position: "absolute",
        left: b.x,
        top: b.y,
        width: b.w,
        height: b.h,
        borderRadius: b.r,
        overflow: "hidden",
        opacity: b.o,
        boxShadow: b.r > 1 ? `0 18px 50px rgba(0,0,0,0.55)${bubbleK ? `, 0 0 0 ${5 + audioLevel * 2}px ${CREAM}, 9px 9px 0 ${5 + audioLevel * 2}px ${P.teal}` : ""}` : undefined,
      }}
    >
      <div style={{ position: "absolute", left: b.w / 2 - b.fx * s, top: b.h / 2 - b.fy * s, width: W * s, height: H * s }}>
        <div style={{ width: W, height: H, transform: `scale(${s})`, transformOrigin: "0 0", filter: "contrast(1.06) saturate(1.02)" }}>
          <SpeakerVideo />
        </div>
      </div>
    </div>
  );
};

// v1226: blur hata diya (user: side mein blur bura lagta hai) -> saaf navy + grid
const STARS = Array.from({ length: 70 }).map((_, i) => [random(`sx${i}`) * 1280, random(`sy${i}`) * 720, 0.6 + random(`sr${i}`) * 1.6, 0.25 + random(`so${i}`) * 0.6]);
const BlurBackdrop: React.FC<{ offset: number }> = () => (
  <AbsoluteFill style={{ background: "radial-gradient(ellipse at 78% 18%, #3a2618 0%, #1a110c 45%, #0c0806 100%)" }}>
    <AbsoluteFill style={{ background: `radial-gradient(circle at 86% 14%, rgba(${AR},0.35) 0%, rgba(${AR},0.08) 9%, rgba(0,0,0,0) 22%)` }} />
    <svg width={1280} height={720} style={{ position: "absolute", inset: 0 }}>
      {STARS.map(([x, y, r, o], i) => <circle key={i} cx={x} cy={y} r={r} fill={CREAM} opacity={o} />)}
    </svg>
  </AbsoluteFill>
);

// ---------- small helpers ----------
const TypeText: React.FC<{ text: string; start: number; cps?: number }> = ({ text, start, cps = 22 }) => {
  const f = useCurrentFrame();
  const n = Math.max(0, Math.floor(((f - start) / V1226_FPS) * cps));
  return <>{text.slice(0, n)}</>;
};

const PopIn: React.FC<{ delay?: number; children: React.ReactNode; style?: React.CSSProperties; rot?: number }> = ({ delay = 0, children, style, rot = 0 }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const s = spring({ frame: f - delay, fps: V1226_FPS, config: { damping: 10, stiffness: 170 } });
  const out = interpolate(f, [durationInFrames - 7, durationInFrames], [1, 0], clamp);
  const drift = Math.sin(f / 25) * 4;
  return (
    <div style={{ position: "absolute", ...style, opacity: Math.min(1, s * 1.4) * out, transform: `scale(${0.85 + 0.15 * s}) rotate(${rot}deg) translateY(${drift}px)` }}>{children}</div>
  );
};

// ---------- graphic plates (b-roll ki jagah motion graphics) ----------
const GridBg: React.FC<{ tone?: string; seed: string }> = ({ tone = P.teal, seed }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const k = f / Math.max(1, durationInFrames);
  return (
    <AbsoluteFill style={{ overflow: "hidden", background: P.char }}>
      <AbsoluteFill
        style={{
          transform: `scale(${1.05 + 0.05 * k})`,
          background: `radial-gradient(ellipse at ${30 + random(seed) * 40}% ${30 + random(seed + "y") * 30}%, ${tone}55 0%, rgba(0,0,0,0) 62%), linear-gradient(135deg, #2a1c14 0%, #0f0a07 100%)`,
        }}
      />
      <AbsoluteFill
        style={{
          opacity: 0.35,
          backgroundImage: `linear-gradient(rgba(${TR},0.18) 1px, transparent 1px), linear-gradient(90deg, rgba(${TR},0.18) 1px, transparent 1px)`,
          backgroundSize: "48px 48px",
          backgroundPosition: `${f * 0.3}px ${f * 0.2}px`,
        }}
      />
    </AbsoluteFill>
  );
};

const SunPlate: React.FC<{ cx?: number; cy?: number }> = ({ cx = 900, cy = 230 }) => {
  const f = useCurrentFrame();
  const pulse = 1 + Math.sin(f / 9) * 0.03;
  const ang = f * 0.15;
  const fx = W - cx;
  const fy = H - cy;
  return (
    <AbsoluteFill style={{ overflow: "hidden", background: "linear-gradient(180deg, #b9d3e6 0%, #e9eef0 45%, #f6e2c2 100%)" }}>
      <AbsoluteFill style={{ background: `radial-gradient(circle at ${cx}px ${cy}px, rgba(255,255,255,1) 0px, rgba(255,250,225,1) ${38 * pulse}px, rgba(255,214,140,0.85) ${90 * pulse}px, rgba(255,180,80,0.35) ${260 * pulse}px, rgba(255,160,60,0) 560px)` }} />
      <svg width={W} height={H} style={{ position: "absolute", inset: 0, mixBlendMode: "screen" }}>
        {Array.from({ length: 14 }).map((_, i) => {
          const a = (i / 14) * Math.PI * 2 + ang * 0.02;
          const len = 700 + (i % 3) * 120;
          return (
            <polygon
              key={i}
              points={`${cx},${cy} ${cx + Math.cos(a - 0.03) * len},${cy + Math.sin(a - 0.03) * len} ${cx + Math.cos(a + 0.03) * len},${cy + Math.sin(a + 0.03) * len}`}
              fill="rgba(255,236,190,0.10)"
            />
          );
        })}
        {[0.25, 0.45, 0.7, 1.1].map((t, i) => (
          <circle key={i} cx={cx + (fx - cx) * t} cy={cy + (fy - cy) * t} r={[22, 50, 14, 80][i]} fill={[`rgba(${TR},0.18)`, `rgba(${AR},0.12)`, "rgba(255,255,255,0.3)", `rgba(${TR},0.08)`][i]} />
        ))}
      </svg>
      <AbsoluteFill style={{ background: "linear-gradient(0deg, rgba(60,40,20,0.35) 0%, rgba(0,0,0,0) 35%)" }} />
    </AbsoluteFill>
  );
};

// v1226 NAYA: MICRO: cell ke scene khud bane hue, chalte hue (img = "mx_...")
const Cell: React.FC<{ x: number; y: number; r: number; c: "a" | "t" | "g" | "r"; o?: number; ph?: number }> = ({ x, y, r, c, o = 1, ph = 0 }) => {
  const f = useCurrentFrame();
  const w = 1 + 0.018 * Math.sin(f / 11 + ph);
  return (
    <g transform={`translate(${x} ${y}) scale(${w} ${2 - w})`} opacity={o}>
      <circle r={r * 1.1} fill={`url(#mx${c})`} opacity={0.22} />
      <circle r={r} fill={`url(#mx${c})`} />
      {r > 22 ? <circle cx={r * 0.18} cy={r * 0.12} r={r * 0.32} fill="rgba(0,0,0,0.3)" /> : null}
      {r > 22 ? <ellipse cx={-r * 0.35} cy={-r * 0.45} rx={r * 0.26} ry={r * 0.14} fill="rgba(255,255,255,0.35)" transform="rotate(-32)" /> : null}
    </g>
  );
};
const Swimmer: React.FC<{ x: number; y: number; a: number; s?: number; ph?: number }> = ({ x, y, a, s = 1, ph = 0 }) => {
  const f = useCurrentFrame();
  let d = "M-9 0";
  for (let i = 1; i <= 12; i++) d += ` L${-9 - i * 6} ${(Math.sin(f / 2.2 + ph - i * 0.65) * i * 0.75).toFixed(1)}`;
  return (
    <g transform={`translate(${x} ${y}) rotate(${a}) scale(${s})`}>
      <path d={d} fill="none" stroke="#BFEFE9" strokeWidth={2.4} strokeLinecap="round" opacity={0.85} />
      <ellipse rx={12} ry={7.5} fill="#E9FFFC" />
    </g>
  );
};
const MicroPlate: React.FC<{ img: string }> = ({ img }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const k = f / Math.max(1, durationInFrames);
  const e = ease(k * 1.15);
  let g: React.ReactNode = null;
  if (img === "mx_egg") {
    g = (
      <>
        <Cell x={900} y={350} r={235} c="a" />
        {Array.from({ length: 26 }).map((_, i) => {
          const a = Math.PI * (0.55 + 0.9 * random("ea" + i));
          const R = 262 + (1 - Math.min(1, k * 1.7 + random("ek" + i) * 0.35)) * (420 + random("er" + i) * 420);
          return <Swimmer key={i} x={900 + Math.cos(a) * R} y={350 + Math.sin(a) * R * 0.95} a={(a * 180) / Math.PI + 180 + Math.sin(f / 9 + i) * 7} ph={i * 1.7} s={1.05} />;
        })}
      </>
    );
  } else if (img === "mx_equal") {
    const d = 270 - 118 * e;
    g = (
      <>
        <Cell x={640 - d} y={350 + Math.sin(f / 16) * 8} r={150} c="g" />
        <Cell x={640 + d} y={350 - Math.sin(f / 16) * 8} r={150} c="g" ph={2} />
        {[-1, 1].map((s) => [0, 1].map((j) => {
          let p = "M0 0";
          for (let i = 1; i <= 12; i++) p += ` L${(i * 11) * -s} ${(Math.sin(f / 4 - i * 0.5 + j * 2) * i * 1.6 + (j ? 22 : -22) * (i / 6)).toFixed(1)}`;
          return <path key={`${s}${j}`} d={p} transform={`translate(${640 + s * (d - 150)} ${350})`} fill="none" stroke="#9BE38F" strokeWidth={4} strokeLinecap="round" opacity={0.8 * (1 - e)} />;
        }))}
      </>
    );
  } else if (img === "mx_war") {
    g = (
      <>
        {[[1040, 210, 120], [1130, 480, 135], [890, 560, 95]].map(([x, y, r], i) => <Cell key={"b" + i} x={x} y={y} r={r} c="t" ph={i * 2} />)}
        {Array.from({ length: 150 }).map((_, i) => {
          const sp = 0.7 + random("ws" + i) * 0.7;
          return <Cell key={i} x={-260 + random("wx" + i) * 620 + e * 620 * sp} y={40 + random("wy" + i) * 640 + Math.sin(f / 8 + i) * 10} r={6 + random("wr" + i) * 9} c="a" ph={i} />;
        })}
        <Cell x={600} y={330} r={58} c="r" o={1 - easeOut((k - 0.35) / 0.35)} />
      </>
    );
  } else if (img === "mx_kancha") {
    const s = easeOut(f / 16);
    g = (
      <>
        <rect x={0} y={590} width={W} height={130} fill="#0a0f16" />
        {[0, 1, 2, 3, 4, 5].map((i) => <path key={i} d={`M800 ${590 - 460 * s} A${230 * s} ${230 * s} 0 0 1 800 590 A${Math.abs(230 * s * Math.cos((i / 6) * Math.PI))} ${230 * s} 0 0 ${i < 3 ? 0 : 1} 800 ${590 - 460 * s}`} fill={[P.red, P.amber, P.white, P.teal, P.white, P.amber][i]} opacity={0.85} />)}
        <Cell x={800} y={590 - 230 * s} r={230 * s} c="a" o={0.55} />
        <circle cx={330} cy={581} r={9} fill="#7fe9ff" stroke="#fff" strokeWidth={1.5} />
        <circle cx={330} cy={581} r={26 + (f % 30)} fill="none" stroke={P.teal} strokeWidth={3} opacity={1 - (f % 30) / 30} />
        <text x={330} y={520} fill={P.teal} fontFamily={FONT} fontWeight={700} fontSize={30} textAnchor="middle">KANCHA</text>
      </>
    );
  } else if (img === "mx_roti") {
    const roti = (x: number, y: number, r: number, key: string, o = 1) => (
      <g key={key} transform={`translate(${x} ${y})`} opacity={o}>
        <circle r={r} fill="#D9A25B" stroke="#8a5a22" strokeWidth={Math.max(2, r * 0.03)} />
        <circle r={r * 0.86} fill="#E8BE7E" />
        {Array.from({ length: 9 }).map((_, i) => <circle key={i} cx={(random(key + i) - 0.5) * r * 1.3} cy={(random(key + "y" + i) - 0.5) * r * 1.3} r={r * (0.04 + random(key + "r" + i) * 0.09)} fill="#8a4f1d" opacity={0.65} />)}
      </g>
    );
    const p = (i: number) => easeOut((f - i) / 9);
    g = (
      <>
        <rect width={W} height={H} fill="#2a1a10" />
        {Array.from({ length: 9 }).map((_, i) => <rect key={i} x={0} y={i * 80} width={W} height={76} fill={i % 2 ? "#3a2415" : "#33200f"} />)}
        {roti(250, 360, 190 * p(0), "big")}
        {roti(640, 360, 95 * p(5), "mid", 1 - 0.45 * ease((k - 0.4) / 0.3))}
        {Array.from({ length: 20 }).map((_, i) => roti(880 + (i % 5) * 82, 210 + Math.floor(i / 5) * 98, 36 * Math.max(0, p(8 + i)), "s" + i))}
      </>
    );
  } else if (img === "mx_mito") {
    g = (
      <>
        <Cell x={640} y={360} r={345} c="g" o={0.35} />
        {Array.from({ length: 16 }).map((_, i) => {
          const L = i < 8;
          const j = i % 8;
          const x = 640 + (L ? -1 : 1) * (250 - 165 * e + (j % 3) * 62) + (e > 0.6 ? Math.sin(f / 1.6 + i) * 5 : 0);
          const y = 200 + Math.floor(j / 1) * 44;
          const c = L ? P.red : P.teal;
          return (
            <g key={i} transform={`translate(${x} ${y}) rotate(${(random("mr" + i) - 0.5) * 50 + Math.sin(f / 10 + i) * 6})`}>
              <rect x={-46} y={-19} width={92} height={38} rx={19} fill={c} opacity={0.9} />
              <path d="M-34 -8 L-24 9 L-12 -9 L0 9 L12 -9 L24 9 L34 -8" fill="none" stroke="rgba(0,0,0,0.5)" strokeWidth={4} />
            </g>
          );
        })}
      </>
    );
  } else if (img === "mx_chr") {
    const chr = (x: number, y: number, s: number, c: string, isY: boolean, o: number) => (
      <g transform={`translate(${x} ${y}) scale(${s})`} fill="none" stroke={c} strokeWidth={44} strokeLinecap="round" opacity={o} style={{ filter: `drop-shadow(0 0 14px ${c})` }}>
        {isY ? <path d="M-45 -70 L0 0 L45 -70 M0 0 L0 80" /> : <path d="M-60 -130 Q0 -20 -60 130 M60 -130 Q0 -20 60 130 M-22 0 L22 0" />}
      </g>
    );
    g = (
      <>
        {chr(420, 350, 1.35, P.teal, false, 1)}
        {chr(880, 390, 1.1 - 0.5 * e, P.red, true, 1 - 0.45 * e)}
        {Array.from({ length: 60 }).map((_, i) => {
          const q = Math.max(0, e - random("cd" + i) * 0.7);
          return <circle key={i} cx={880 + (random("cx" + i) - 0.5) * 130 + q * 260 * random("cv" + i)} cy={390 + (random("cy" + i) - 0.5) * 180 - q * 190 * random("cw" + i)} r={3 + random("cr" + i) * 4} fill={P.red} opacity={q > 0 ? Math.max(0, 0.9 - q) : 0} />;
        })}
      </>
    );
  }
  return (
    <AbsoluteFill style={{ overflow: "hidden", background: "radial-gradient(ellipse at 50% 45%, #14303a 0%, #070B12 80%)" }}>
      <svg width="100%" height="100%" viewBox={`0 0 ${W} ${H}`} preserveAspectRatio="xMidYMid slice" style={{ position: "absolute", inset: 0, transform: `scale(${1.0 + 0.04 * k})` }}>
        <defs>
          {([["a", "#FFF0CF", P.amber, "#7a4a00"], ["t", "#D6FFFA", P.teal, "#06423c"], ["g", "#E6FFD9", "#5DBB4F", "#14401a"], ["r", "#FFD9D9", P.red, "#4d070b"]] as const).map(([id, a, b, c]) => (
            <radialGradient key={id} id={"mx" + id} cx="40%" cy="36%" r="68%"><stop offset="0%" stopColor={a} /><stop offset="50%" stopColor={b} /><stop offset="100%" stopColor={c} /></radialGradient>
          ))}
        </defs>
        {Array.from({ length: 40 }).map((_, i) => <circle key={"d" + i} cx={(random("dx" + i) * W + f * 0.4) % W} cy={random("dy" + i) * H} r={1 + random("dr" + i) * 2.5} fill="#9adfe0" opacity={0.25} />)}
        {g}
      </svg>
    </AbsoluteFill>
  );
};
// asli tasveer (free license) — slow Ken Burns
const ImgPlate: React.FC<{ img: string; dim?: number }> = ({ img, dim = 0 }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const k = f / Math.max(1, durationInFrames);
  const dx = (random(img) - 0.5) * 40;
  if (img.startsWith("mx_")) return <><MicroPlate img={img} />{dim > 0 ? <AbsoluteFill style={{ background: `rgba(0,0,0,${dim})` }} /> : null}</>;
  return (
    <AbsoluteFill style={{ overflow: "hidden", background: "#000" }}>
      <Img src={staticFile(`v1226img/${img}.jpg`)} style={{ width: "100%", height: "100%", objectFit: "cover", objectPosition: "50% 28%", transform: `scale(${1.12 - 0.08 * k}) translateX(${dx * k}px)` }} />
      {dim > 0 ? <AbsoluteFill style={{ background: `rgba(0,0,0,${dim})` }} /> : null}
    </AbsoluteFill>
  );
};
const CRED = credits as Record<string, { license: string; artist: string }>;
const CreditTag: React.FC<{ img: string }> = ({ img }) => {
  const c = CRED[img];
  if (!c) return null;
  const pd = /public domain|cc0/i.test(c.license);
  return (
    <div style={{ position: "absolute", right: 14, bottom: 10, fontFamily: FONT, fontSize: 12, color: "rgba(255,255,255,0.75)", background: "rgba(0,0,0,0.45)", padding: "2px 8px", borderRadius: 4 }}>
      {c.license === "AI generated" ? "AI image (asli tasveer nahi)" : <>Image: Wikimedia Commons{pd ? " (public domain)" : ` · ${c.artist ? c.artist + " · " : ""}${c.license}`}</>}
    </div>
  );
};

// simple line icons (no emoji)
const Icon: React.FC<{ name?: string; size?: number; color?: string }> = ({ name, size = 120, color = P.amber }) => {
  const f = useCurrentFrame();
  const sw = 6;
  const common = { fill: "none", stroke: color, strokeWidth: sw, strokeLinecap: "round" as const, strokeLinejoin: "round" as const };
  const rot = f * 0.6;
  const g = (() => {
    switch (name) {
      case "sun":
        return (
          <g>
            <circle cx={60} cy={60} r={22} {...common} />
            <g transform={`rotate(${rot} 60 60)`}>
              {Array.from({ length: 8 }).map((_, i) => {
                const a = (i / 8) * Math.PI * 2;
                return <line key={i} x1={60 + Math.cos(a) * 34} y1={60 + Math.sin(a) * 34} x2={60 + Math.cos(a) * 48} y2={60 + Math.sin(a) * 48} {...common} />;
              })}
            </g>
          </g>
        );
      case "eye":
        return (
          <g>
            <path d="M10 60 Q60 15 110 60 Q60 105 10 60 Z" {...common} />
            <circle cx={60} cy={60} r={16 + Math.sin(f / 8) * 2} {...common} />
            <circle cx={60} cy={60} r={5} fill={color} />
          </g>
        );
      case "clock":
        return (
          <g>
            <circle cx={60} cy={60} r={46} {...common} />
            <line x1={60} y1={60} x2={60} y2={30} {...common} />
            <line x1={60} y1={60} x2={60 + Math.cos((f / 40) * Math.PI * 2 - Math.PI / 2) * 34} y2={60 + Math.sin((f / 40) * Math.PI * 2 - Math.PI / 2) * 34} {...common} />
          </g>
        );
      case "warn":
        return (
          <g>
            <path d="M60 12 L110 104 L10 104 Z" {...common} />
            <line x1={60} y1={45} x2={60} y2={74} {...common} />
            <circle cx={60} cy={88} r={4} fill={color} />
          </g>
        );
      case "globe":
        return (
          <g>
            <circle cx={60} cy={60} r={46} {...common} />
            <ellipse cx={60} cy={60} rx={20 + Math.sin(f / 12) * 6} ry={46} {...common} />
            <line x1={14} y1={60} x2={106} y2={60} {...common} />
          </g>
        );
      case "brain":
        return (
          <g>
            <path d="M60 20 C30 15 15 40 25 60 C10 80 35 105 60 98 C85 105 110 80 95 60 C105 40 90 15 60 20 Z" {...common} />
            <line x1={60} y1={20} x2={60} y2={98} {...common} />
          </g>
        );
      case "light":
        return (
          <g>
            <circle cx={22} cy={60} r={12} fill={color} />
            {[0, 1, 2].map((i) => {
              const x = ((f * 3 + i * 30) % 90) + 30;
              return <line key={i} x1={x} y1={60} x2={x + 16} y2={60} {...common} />;
            })}
          </g>
        );
      case "thermo":
        return (
          <g>
            <rect x={48} y={12} width={24} height={72} rx={12} {...common} />
            <circle cx={60} cy={96} r={16} {...common} />
            <line x1={60} y1={96} x2={60} y2={84 - ((Math.sin(f / 10) + 1) / 2) * 50} {...common} />
          </g>
        );
      case "shield":
        return (
          <g>
            <path d="M60 10 L102 26 L98 70 Q90 98 60 110 Q30 98 22 70 L18 26 Z" {...common} />
            <path d="M42 60 L56 74 L80 46" {...common} />
          </g>
        );
      case "question":
        return (
          <g>
            <path d="M38 40 Q38 16 60 16 Q84 16 84 38 Q84 54 64 62 L62 76" {...common} />
            <circle cx={62} cy={96} r={5} fill={color} />
          </g>
        );
      default:
        return <circle cx={60} cy={60} r={40} {...common} />;
    }
  })();
  return (
    <svg width={size} height={size} viewBox="0 0 120 120" style={{ filter: `drop-shadow(0 0 12px ${color}88)` }}>
      {g}
    </svg>
  );
};

// Info panel (side window ke andar)
// v1226 NAYA b-roll card: "moon print" — cream paper, photo upar, ink text neeche, numbered lines, rose hard shadow
const InfoPanel: React.FC<{ ev: Ev }> = ({ ev }) => {
  const f = useCurrentFrame();
  const col = toneC(ev.tone);
  const ink = "#1d140f";
  const scan = interpolate(f, [6, 22], [0, 1], { ...clamp, easing: easeOut });
  const hasPic = !!ev.img;
  const nLines = (ev.lines ?? []).length;
  const picH = hasPic ? (nLines > 1 ? 300 : 340) : 0;
  return (
    <AbsoluteFill style={{ background: CREAM }}>
      {hasPic ? (
        <div style={{ position: "absolute", left: 18, top: 18, right: 18, height: picH, overflow: "hidden", borderRadius: 6 }}>
          <ImgPlate img={ev.img!} />
          <AbsoluteFill style={{ background: `linear-gradient(180deg, rgba(0,0,0,0) 60%, rgba(${NR},0.55) 100%)` }} />
          <div style={{ position: "absolute", left: 12, top: 12, background: col, color: ink, ...cond, fontSize: 15, letterSpacing: 3, padding: "3px 10px", borderRadius: 30 }}>{ev.sub ?? ""}</div>
        </div>
      ) : (
        <AbsoluteFill style={{ background: `repeating-linear-gradient(0deg, rgba(0,0,0,0.035) 0 2px, transparent 2px 34px)` }} />
      )}
      {!hasPic && ev.icon && ev.icon !== "sun" ? (
        <div style={{ position: "absolute", right: 40, top: 40, width: 170, height: 170, borderRadius: 90, background: ink, display: "flex", alignItems: "center", justifyContent: "center", transform: `scale(${spring({ frame: f - 4, fps: V1226_FPS, config: { damping: 12 } })}) rotate(${(1 - scan) * -40}deg)` }}>
          <Icon name={ev.icon} color={col} size={110} />
        </div>
      ) : null}
      <div style={{ position: "absolute", left: 34, right: 34, top: hasPic ? picH + 40 : 60 }}>
        {!hasPic ? <div style={{ display: "inline-block", background: ink, color: col, ...cond, fontSize: 15, letterSpacing: 3, padding: "3px 10px", borderRadius: 30, marginBottom: 16 }}>{ev.sub ?? ""}</div> : null}
        <div style={{ ...cond, fontSize: hasPic ? 46 : 58, lineHeight: 1.0, color: ink, textTransform: "uppercase", maxWidth: hasPic ? 600 : 400 }}>
          <TypeText text={ev.title ?? ""} start={3} cps={40} />
        </div>
        <svg width={260} height={16} style={{ display: "block", marginTop: 6, marginBottom: 12 }}>
          <path d="M2 10 Q 40 2 80 9 T 160 8 T 258 7" stroke={P.teal} strokeWidth={5} fill="none" strokeLinecap="round" strokeDasharray={300} strokeDashoffset={300 * (1 - scan)} />
        </svg>
        {(ev.lines ?? []).map((l, i) => {
          const o = spring({ frame: f - 14 - i * 9, fps: V1226_FPS, config: { damping: 14 } });
          return (
            <div key={i} style={{ display: "flex", gap: 12, alignItems: "center", opacity: o, transform: `translateY(${(1 - o) * 18}px)`, marginBottom: 8 }}>
              <div style={{ width: 28, height: 28, borderRadius: 14, background: ink, color: col, ...cond, fontSize: 16, display: "flex", alignItems: "center", justifyContent: "center", flexShrink: 0 }}>{i + 1}</div>
              <div style={{ fontFamily: FONT, fontSize: 25, lineHeight: 1.15, color: "rgba(29,20,15,0.9)" }}>{l}</div>
            </div>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

// Layout A (v1226): card neeche se vertical wipe mein khulta hai, upar wipe ho kar band; rose hard shadow
const SideWindow: React.FC<{ ev: Ev }> = ({ ev }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const inn = interpolate(f, [1, 13], [0, 1], { ...clamp, easing: easeOut });
  const out = interpolate(f, [durationInFrames - 12, durationInFrames - 1], [0, 1], { ...clamp, easing: easeOut });
  const right = ev.side !== "L"; // panel side
  const x = right ? 590 : 50;
  const sh = 14 * inn * (1 - out);
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ opacity: inn * (1 - out) }}>
        <BlurBackdrop offset={S(ev.at)} />
        <AbsoluteFill style={{ background: `rgba(${NR},0.35)` }} />
      </AbsoluteFill>
      <div style={{ position: "absolute", left: x, top: 64 + (1 - inn) * 40 - out * 40, width: 640, height: 592, filter: `drop-shadow(${right ? sh : -sh}px ${sh}px 0 ${P.teal})` }}>
        <div style={{ position: "absolute", inset: 0, borderRadius: 10, overflow: "hidden", clipPath: `inset(${out * 100}% 0 ${(1 - inn) * 100}% 0 round 10px)` }}>
          <InfoPanel ev={ev} />
        </div>
      </div>
    </AbsoluteFill>
  );
};

// Layout C: speaker window (asli background) over full sun/grid plate
const StageC: React.FC<{ ev: Ev }> = ({ ev }) => {
  const f = useCurrentFrame();
  const inn = interpolate(f, [0, 10], [0, 1], { ...clamp, easing: easeOut });
  const ww = 520;
  const wh = 600;
  const s = wh / H;
  const left = ev.side === "R" ? W - ww - 60 : 60;
  return (
    <AbsoluteFill>
      {ev.img ? <ImgPlate img={ev.img} dim={0.35} /> : ev.icon === "sun" ? <SunPlate /> : <GridBg tone={toneC(ev.tone)} seed={ev.title ?? "c"} />}
      <div style={{ position: "absolute", left: left + (1 - inn) * (ev.side === "R" ? 120 : -120), top: (H - wh) / 2, width: ww, height: wh, borderRadius: "200px 200px 14px 14px", overflow: "hidden", opacity: inn, boxShadow: `0 0 0 6px ${CREAM}, ${ev.side === "R" ? -14 : 14}px 14px 0 6px ${P.teal}` }}>
        <div style={{ position: "absolute", left: ww / 2 - (W * s) / 2, top: 0, width: W * s, height: H * s }}>
          <div style={{ width: W, height: H, transform: `scale(${s})`, transformOrigin: "0 0" }}>
            <SpeakerVideo offset={S(ev.at)} />
          </div>
        </div>
      </div>
      {ev.title ? (
        <PopIn delay={8} style={{ left: ev.side === "R" ? 70 : 640, top: 120, width: 560 }}>
          <div style={{ ...cond, fontSize: 72, lineHeight: 0.95, color: ev.icon === "sun" && !ev.img ? "#1b1206" : P.white, textTransform: "uppercase", textShadow: ev.img ? "0 4px 18px #000" : undefined }}>{ev.title}</div>
          {ev.sub ? <div style={{ display: "inline-block", marginTop: 14, background: "#000", color: P.white, ...cond, fontSize: 26, padding: "5px 14px" }}>{ev.sub}</div> : null}
        </PopIn>
      ) : null}
    </AbsoluteFill>
  );
};

// Layout D: full graphic cutaway (speaker bubble on top)
const BigCutaway: React.FC<{ ev: Ev }> = ({ ev }) => {
  const f = useCurrentFrame();
  const low = /^(mx_|psg|eegcap|lincoln|lamon|jouvet|album|oldhands|lions|scared|fist|gypsy|falling|labmice|lab_|boy_|sleeper|paralysed|punch|reunion|hospice|doctor|phone|flying|running|caveman|shadow|cat|freud|nightmare|mouse|dream|wh_|newborn|nurse|two_cribs|spinyrat|whiptail|macaque|mouse|celegans|volvox|schizo|tetra|school|mother|en_|gd_|of_|ym_|dz_exam)/.test(ev.img ?? ""); // chehra na chhupe
  const bub = (ev as { nobub?: boolean }).nobub ? null : ev.side ?? "R"; // gola title ko na chhupaye
  const col = toneC(ev.tone);
  const txt = interpolate(f, [3, 16], [0, 1], { ...clamp, easing: easeOut });
  return (
    <AbsoluteFill>
      {ev.img ? <ImgPlate img={ev.img} /> : ev.icon === "sun" ? <SunPlate /> : <GridBg tone={col} seed={ev.title ?? "d"} />}
      {ev.img ? <AbsoluteFill style={{ background: "radial-gradient(ellipse at center, rgba(0,0,0,0.55) 0%, rgba(0,0,0,0.25) 70%)", opacity: low ? 0.35 : 1 }} /> : null}
      {low && !ev.img?.startsWith("mx_") ? <AbsoluteFill style={{ background: "linear-gradient(0deg, rgba(0,0,0,0.85) 0%, rgba(0,0,0,0.6) 32%, rgba(0,0,0,0) 62%)" }} /> : null}
      <AbsoluteFill style={{ alignItems: "center", justifyContent: low ? "flex-end" : "center", paddingBottom: low ? 178 : 0, paddingLeft: low && bub === "L" ? 290 : 0, paddingRight: low && bub === "R" ? 290 : 0, textAlign: "center" }}>
        {ev.icon && ev.icon !== "sun" && !ev.img ? (
          <div style={{ marginBottom: 20, transform: `scale(${spring({ frame: f, fps: V1226_FPS, config: { damping: 12 } })})` }}>
            <Icon name={ev.icon} color={col} size={150} />
          </div>
        ) : null}
        <div style={{ ...cond, fontSize: low ? 78 : 120, lineHeight: 0.95, color: ev.icon === "sun" && !ev.img ? "#1b1206" : P.white, textShadow: ev.img ? "0 6px 24px #000" : undefined, letterSpacing: 6 * txt, opacity: txt, textTransform: "uppercase", maxWidth: low && bub ? 940 : 1100 }}>{ev.title}</div>
        {ev.sub ? (
          <div style={{ marginTop: 22, background: col, color: "#000", ...cond, fontSize: 32, padding: "6px 20px", clipPath: `inset(0 ${(1 - interpolate(f, [12, 22], [0, 1], clamp)) * 100}% 0 0)` }}>{ev.sub}</div>
        ) : null}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// Chapter card (v1226): night sky, number left in solid moon disc, title right, sleep-wave line draws
const ChapterCard: React.FC<{ ev: Ev }> = ({ ev }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const txt = interpolate(f, [3, 14], [0, 1], { ...clamp, easing: easeOut });
  const disc = spring({ frame: f, fps: V1226_FPS, config: { damping: 13 } });
  const out = interpolate(f, [durationInFrames - 8, durationInFrames], [1, 0], clamp);
  const wave = Array.from({ length: 60 }).map((_, i) => `${i === 0 ? "M" : "L"}${i * 10} ${20 + Math.sin(i / 3) * (i < 30 ? 14 : 14 * Math.max(0.15, 1 - (i - 30) / 25))}`).join(" ");
  return (
    <AbsoluteFill style={{ opacity: out }}>
      <BlurBackdrop offset={S(ev.at)} />
      <div style={{ position: "absolute", left: 200, top: 210, width: 260, height: 260, borderRadius: 130, background: P.amber, transform: `scale(${disc})`, boxShadow: `0 0 80px rgba(${AR},0.45)`, display: "flex", alignItems: "center", justifyContent: "center" }}>
        <div style={{ ...cond, fontSize: 150, color: P.ink, lineHeight: 1 }}>{ev.num}</div>
      </div>
      <div style={{ position: "absolute", left: 510, top: 250, width: 640, clipPath: `inset(0 ${(1 - txt) * 100}% 0 0)` }}>
        <div style={{ ...cond, fontSize: 18, letterSpacing: 8, color: P.teal }}>CHAPTER {ev.num}</div>
        <div style={{ ...cond, fontSize: 74, lineHeight: 0.95, color: CREAM, textTransform: "uppercase", marginTop: 8 }}>{ev.title}</div>
        <svg width={600} height={40} style={{ marginTop: 16 }}>
          <path d={wave} stroke={P.teal} strokeWidth={4} fill="none" strokeDasharray={900} strokeDashoffset={900 * (1 - txt)} strokeLinecap="round" />
        </svg>
      </div>
    </AbsoluteFill>
  );
};

// ---------- overlays ----------
const DateTag: React.FC<{ text: string }> = ({ text }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const out = interpolate(f, [durationInFrames - 6, durationInFrames], [1, 0], clamp);
  const inn = interpolate(f, [3, 9], [0, 1], clamp);
  return (
    <div style={{ position: "absolute", left: 40, top: 44, display: "flex", opacity: inn * out, transform: `translateX(${(1 - inn) * -30}px)` }}>
      <div style={{ width: 8, background: P.amber }} />
      <div style={{ background: "#000", color: P.white, ...cond, fontSize: 34, padding: "6px 16px 4px" }}>
        <TypeText text={text} start={4} />
      </div>
    </div>
  );
};

const LocationTag: React.FC<{ text: string }> = ({ text }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const w = interpolate(f, [2, 10], [0, 1], { ...clamp, easing: easeOut });
  const out = interpolate(f, [durationInFrames - 6, durationInFrames], [1, 0], clamp);
  return (
    <div style={{ position: "absolute", left: "50%", top: 80, transform: "translateX(-50%)", background: P.amber, color: "#000", ...cond, fontSize: 30, padding: "4px 18px 2px", opacity: out, clipPath: `inset(0 ${(1 - w) * 100}% 0 0)` }}>
      <TypeText text={text} start={6} cps={30} />
    </div>
  );
};

let worldCache: { features: { properties: { name: string }; geometry: unknown }[] } | null = null;
const MiniMap: React.FC<{ ev: Ev }> = ({ ev }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const [world, setWorld] = useState(worldCache);
  const [handle] = useState(() => (worldCache ? null : delayRender("minimap")));
  useEffect(() => {
    if (worldCache) return;
    fetch(staticFile("maps/countries-110m.json"))
      .then((r) => r.json())
      .then((topo) => {
        worldCache = feature(topo, topo.objects.countries) as never;
        setWorld(worldCache);
        if (handle !== null) continueRender(handle);
      })
      .catch((e) => cancelRender(e));
  }, [handle]);
  if (!world) return null;
  const lon = ev.lon ?? 67.01;
  const lat = ev.lat ?? 24.86;
  const sz = 176;
  const inn = spring({ frame: f, fps: V1226_FPS, config: { damping: 14 } });
  const out = interpolate(f, [durationInFrames - 8, durationInFrames], [1, 0], clamp);
  const z = interpolate(f, [0, 40], [1, 2.2], { ...clamp, easing: easeOut });
  const proj = geoMercator().scale((ev.speed ?? 420) * z).center([lon, lat + 0.6]).translate([sz / 2, sz / 2]);
  const path = geoPath(proj);
  const k = proj([lon, lat]) ?? [sz / 2, sz / 2];
  const pulse = (f % 30) / 30;
  return (
    <div style={{ position: "absolute", right: 34, top: 30, width: sz, height: sz, opacity: inn * out, transform: `scale(${0.7 + 0.3 * inn})` }}>
      <div style={{ width: sz, height: sz, borderRadius: sz, overflow: "hidden", background: "#0b1420", boxShadow: `0 0 0 3px rgba(255,255,255,0.85), 0 10px 30px rgba(0,0,0,0.6)` }}>
        <svg width={sz} height={sz}>
          {world.features.map((ft, i) => (
            <path key={i} d={path(ft as never) ?? ""} fill={ft.properties.name === "Pakistan" ? "#5b6370" : "#2b313a"} stroke="#11161d" strokeWidth={0.8} />
          ))}
          <circle cx={k[0]} cy={k[1]} r={6 + pulse * 22} fill="none" stroke={P.red} strokeWidth={2} opacity={1 - pulse} />
          <circle cx={k[0]} cy={k[1]} r={6} fill={P.red} stroke="#fff" strokeWidth={2} />
        </svg>
        <div style={{ position: "absolute", inset: 0, borderRadius: sz, background: "radial-gradient(circle, rgba(0,0,0,0) 55%, rgba(0,0,0,0.6) 100%)" }} />
      </div>
      <div style={{ position: "absolute", left: "50%", bottom: -14, transform: "translateX(-50%)", background: "#000", color: P.white, ...cond, fontSize: 16, padding: "3px 10px", letterSpacing: 2, whiteSpace: "nowrap" }}>{ev.place ?? "KARACHI"}</div>
    </div>
  );
};

const GlossaryPop: React.FC<{ ev: Ev }> = ({ ev }) => (
  <PopIn rot={-1.5} style={{ left: ev.side === "L" ? 60 : 820, top: 96 }}>
    <div style={{ display: "flex", alignItems: "center", gap: 14, background: P.navySolid, borderLeft: `6px solid ${P.teal}`, padding: "10px 18px", boxShadow: "0 10px 30px rgba(0,0,0,0.5)", maxWidth: 440 }}>
      {ev.img ? (
        <div style={{ width: 96, height: 96, borderRadius: 96, overflow: "hidden", border: `3px solid ${P.amber}`, flexShrink: 0 }}>
          <Img src={staticFile(`v1226img/${ev.img}.jpg`)} style={{ width: "100%", height: "100%", objectFit: "cover", objectPosition: "50% 25%" }} />
        </div>
      ) : null}
      <div>
        <div style={{ ...cond, fontSize: 30, color: P.amber, textTransform: "uppercase" }}>{ev.title}</div>
        <div style={{ fontFamily: FONT, fontSize: 19, color: P.white }}>{ev.sub}</div>
      </div>
    </div>
  </PopIn>
);

const CounterBadge: React.FC<{ ev: Ev }> = ({ ev }) => {
  const f = useCurrentFrame();
  const v = ev.value ?? 0;
  const n = interpolate(f, [4, 26], [0, v], { ...clamp, easing: easeOut });
  const shown = Number.isInteger(v) ? Math.round(n).toLocaleString("en-US") : n.toFixed((String(v).split(".")[1] ?? "0").length);
  return (
    <PopIn style={ev.side === "L" ? { left: 90, top: 150 } : { right: 60, top: 150 }}>
      <div style={{ textAlign: "center", background: `rgba(${NR},0.82)`, padding: "14px 34px 12px", borderRadius: 14, border: `2px solid ${toneC(ev.tone)}` }}>
        <div style={{ fontFamily: "Consolas, monospace", fontWeight: 700, fontSize: 96, lineHeight: 1, color: toneC(ev.tone) }}>{shown}</div>
        <div style={{ ...cond, fontSize: 26, color: P.white, letterSpacing: 4, textTransform: "uppercase" }}>{ev.label}</div>
        {ev.sub ? <div style={{ fontFamily: FONT, fontSize: 15, color: "rgba(255,255,255,0.65)", marginTop: 2 }}>{ev.sub}</div> : null}
      </div>
    </PopIn>
  );
};

const FloatCard: React.FC<{ ev: Ev }> = ({ ev }) => (
  <PopIn delay={3} rot={ev.side === "L" ? -3 : 3} style={{ left: ev.side === "L" ? 70 : 890, top: 110 }}>
    <div style={{ width: 300, background: "#fff", padding: 10, paddingBottom: 14, boxShadow: "0 20px 50px rgba(0,0,0,0.6)" }}>
      <div style={{ width: 280, height: 220, position: "relative", overflow: "hidden", display: "flex", alignItems: "center", justifyContent: "center" }}>
        {ev.img ? <ImgPlate img={ev.img} /> : ev.icon === "sun" ? <SunPlate cx={200} cy={70} /> : <GridBg tone={toneC(ev.tone)} seed={ev.title ?? "f"} />}
        {ev.icon && ev.icon !== "sun" && !ev.img ? (
          <div style={{ position: "relative" }}>
            <Icon name={ev.icon} color={toneC(ev.tone)} size={130} />
          </div>
        ) : null}
      </div>
      <div style={{ ...cond, fontSize: 28, color: "#111", marginTop: 8, textTransform: "uppercase" }}>{ev.title}</div>
      {ev.sub ? <div style={{ fontFamily: FONT, fontSize: 15, color: "#555" }}>{ev.sub}</div> : null}
    </div>
  </PopIn>
);

// Fact chip (v1226): cream ticket + moon disc label, rises from below with a small tilt settle
const FactChip: React.FC<{ ev: Ev }> = ({ ev }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const k = spring({ frame: f, fps: V1226_FPS, config: { damping: 13 } });
  const out = interpolate(f, [durationInFrames - 8, durationInFrames], [1, 0], clamp);
  return (
    <div style={{ position: "absolute", left: 44, top: 452 + (1 - k) * 80, opacity: out * Math.min(1, k * 1.5), transform: `rotate(${(1 - k) * -6}deg)`, display: "flex", alignItems: "center", filter: `drop-shadow(6px 6px 0 ${P.teal})` }}>
      <div style={{ width: 62, height: 62, borderRadius: 31, background: P.amber, color: P.ink, ...cond, fontSize: 15, display: "flex", alignItems: "center", justifyContent: "center", textAlign: "center", lineHeight: 1, zIndex: 1, border: `3px solid ${CREAM}` }}>{ev.label ?? "FACT"}</div>
      <div style={{ background: CREAM, color: "#1d140f", ...cond, fontSize: 25, padding: "9px 18px 9px 26px", marginLeft: -16, borderRadius: "0 8px 8px 0", textTransform: "uppercase" }}>
        {ev.text} {ev.hi ? <span style={{ background: "#1d140f", color: P.amber, padding: "0 7px", borderRadius: 4 }}>{ev.hi}</span> : null}
      </div>
    </div>
  );
};

const PinnedQuote: React.FC<{ ev: Ev; words: Word[] }> = ({ ev, words }) => {
  const f = useCurrentFrame();
  const t = ev.at + f / V1226_FPS;
  const inn = spring({ frame: f, fps: V1226_FPS, config: { damping: 15 } });
  const qw = words.filter((w) => w.s >= ev.at - 0.05 && w.s < ev.at + ev.dur);
  return (
    <div style={{ position: "absolute", left: 740, top: 130, width: 560, opacity: inn, transform: `translateX(${(1 - inn) * 60}px)` }}>
      <div style={{ background: "linear-gradient(135deg, #16263b 0%, #0b1522 100%)", border: "1px solid rgba(255,255,255,0.14)", borderRight: "none", borderRadius: "18px 0 0 18px", padding: "26px 70px 22px 30px", boxShadow: "0 20px 60px rgba(0,0,0,0.55)" }}>
        <div style={{ fontFamily: "Georgia, serif", fontSize: 90, lineHeight: 0.6, color: P.amber, height: 40 }}>“</div>
        <div style={{ fontFamily: "Georgia, serif", fontSize: 34, lineHeight: 1.25, color: P.white }}>
          {qw.map((w, i) => (
            <span key={i} style={{ opacity: t >= w.s - 0.05 ? 1 : 0.12, color: RED_W.has(w.text.toLowerCase()) && t >= w.s ? "#ff5a5f" : undefined }}>
              {w.text.replace(/-/g, " ")}{" "}
            </span>
          ))}
        </div>
        {ev.by ? <div style={{ ...cond, fontSize: 18, color: P.teal, marginTop: 14, letterSpacing: 2 }}>— {ev.by}</div> : null}
      </div>
    </div>
  );
};

const SourceChip: React.FC<{ text: string }> = ({ text }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const o = interpolate(f, [0, 8, durationInFrames - 8, durationInFrames], [0, 1, 1, 0], clamp);
  return (
    <div style={{ position: "absolute", left: 34, top: 650, opacity: o, display: "flex", alignItems: "center", gap: 8, background: `rgba(${NR},0.7)`, border: "1px solid rgba(255,255,255,0.18)", borderRadius: 30, padding: "5px 14px", color: P.white, fontFamily: FONT, fontSize: 16 }}>
      <span style={{ color: P.teal }}>●</span>
      {text}
    </div>
  );
};

const CHAPTERS = plan.chapters as { at: number; name: string }[];
const END_AT = plan.endAt as number;
// v1226 chapter bar: top-right floating capsule, har chapter alag pill segment, active label pill + moon dot
const ProgressBar: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / V1226_FPS;
  const vis = interpolate(t, [END_AT, END_AT + 0.4], [1, 0], clamp);
  const ai = Math.max(0, CHAPTERS.filter((c) => c.at <= t).length - 1);
  const active = CHAPTERS[ai];
  const since = t - active.at;
  const labelO = interpolate(since, [0, 0.25, 3.0, 3.4], [0, 1, 1, 0.0], clamp);
  const BW = 360, GAP = 5, n = CHAPTERS.length;
  const segW = (BW - GAP * (n - 1)) / n;
  return (
    <AbsoluteFill style={{ opacity: vis }}>
      <div style={{ position: "absolute", right: 28, top: 16, display: "flex", gap: GAP, padding: 6, borderRadius: 20, background: "rgba(20,12,9,0.55)" }}>
        {CHAPTERS.map((c, i) => {
          const end = CHAPTERS[i + 1]?.at ?? END_AT;
          const fill = Math.max(0, Math.min(1, (t - c.at) / Math.max(0.1, end - c.at)));
          return (
            <div key={i} style={{ width: segW, height: 7, borderRadius: 4, background: "rgba(245,235,221,0.18)", overflow: "hidden" }}>
              <div style={{ width: `${fill * 100}%`, height: "100%", background: i === ai ? P.amber : CREAM, opacity: i === ai ? 1 : 0.7 }} />
            </div>
          );
        })}
      </div>
      <div style={{ position: "absolute", right: 28, top: 40, opacity: labelO, transform: `translateY(${(1 - labelO) * -6}px)`, display: "flex", alignItems: "center", gap: 8, background: CREAM, borderRadius: 20, padding: "4px 14px 4px 6px" }}>
        <div style={{ width: 18, height: 18, borderRadius: 9, background: P.amber, boxShadow: `inset -5px -2px 0 ${P.teal}` }} />
        <div style={{ ...cond, fontSize: 16, color: "#1d140f", letterSpacing: 2 }}>{active.name}</div>
      </div>
    </AbsoluteFill>
  );
};

// ---------- captions ----------
type Chunk = { words: Word[]; s: number; e: number };
const buildChunks = (words: Word[]): Chunk[] => {
  const out: Chunk[] = [];
  let cur: Word[] = [];
  const flush = () => {
    if (cur.length) out.push({ words: cur, s: cur[0].s, e: cur[cur.length - 1].e });
    cur = [];
  };
  words.forEach((w, i) => {
    const prev = words[i - 1];
    const chars = cur.map((c) => c.text).join(" ").length + w.text.length;
    if (cur.length && (cur.length >= 3 || chars > 19 || (prev && w.s - prev.e > 0.3) || /[.?!]$/.test(prev?.text ?? ""))) flush();
    cur.push(w);
  });
  flush();
  return out.map((c, i) => ({ ...c, e: i + 1 < out.length ? Math.min(out[i + 1].s, c.e + 0.6) : c.e + 0.4 }));
};
const WORDS: Word[] = (caps as { text: string; s: number; e: number }[]).map((c) => ({ text: c.text, s: c.s, e: c.e }));
const CHUNKS = buildChunks(WORDS);
const NO_CAP = EVENTS.filter((e) => e.kind === "quote" || e.kind === "satiate" || e.kind === "bigtext" || e.kind === "cnslam" || e.kind === "cnsplit" || e.kind === "cd").map((e) => [e.at, e.at + e.dur]);
const clean = (s: string) => s.toLowerCase().replace(/[.,?!:;"“”']/g, "");

// v1226 captions: box nahi — cream outlined text, bolta lafz rose marker underline, number/naam tilted moon box
const Captions: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / V1226_FPS;
  if (NO_CAP.some(([a, b]) => t >= a - 0.05 && t < b)) return null;
  const c = CHUNKS.find((k) => t >= k.s && t < k.e);
  if (!c) return null;
  const local = (t - c.s) * V1226_FPS;
  const pop = interpolate(local, [0, 4], [0.9, 1], clamp);
  // layout ke hisaab se jagah: side panel / speaker window ke upar na aaye
  const bg = EVENTS.find((e) => t >= e.at && t < e.at + e.dur && (e.kind === "side" || e.kind === "stageC" || e.kind === "end"));
  let top = 560;
  let left = 0;
  let right = 0;
  if (bg?.kind === "side" || bg?.kind === "end") top = 662;
  if (EVENTS.some((e) => (e.kind === "agecurve" || e.kind === "eog" || e.kind === "pct") && t >= e.at && t < e.at + e.dur)) top = 632;
  if (bg?.kind === "stageC") {
    if (bg.side === "R") right = 600;
    else left = 600;
  }
  return (
    <div style={{ position: "absolute", left, right, top, display: "flex", justifyContent: "center" }}>
      <div style={{ display: "flex", gap: 10, padding: "4px 10px", transform: `scale(${pop}) translateY(${(1 - pop) * 60}px)` }}>
        {c.words.map((w, i) => {
          if (t < w.s - 0.04) return null;
          const key = clean(w.text);
          const isAmber = AMBER_W.has(key) || /^\d/.test(key);
          const isRed = RED_W.has(key);
          const active = t >= w.s && t < (c.words[i + 1]?.s ?? c.e);
          const boxed = isAmber || isRed;
          return (
            <span
              key={i}
              style={{
                ...cond,
                lineHeight: 1.15,
                textTransform: "uppercase",
                fontSize: 42,
                padding: boxed || active ? "0 8px" : 0,
                borderRadius: boxed ? 6 : 3,
                transform: boxed ? "rotate(-2deg)" : undefined,
                background: isRed ? P.red : isAmber ? P.amber : active ? `linear-gradient(0deg, rgba(${TR},0.95) 0 38%, transparent 38%)` : "transparent",
                color: isRed ? "#fff" : isAmber ? P.ink : CREAM,
                textShadow: boxed ? undefined : "0 3px 0 #140c09, 0 -2px 0 #140c09, 2px 0 0 #140c09, -2px 0 0 #140c09, 0 6px 14px rgba(0,0,0,0.7)",
              }}
            >
              {w.text.replace(/-/g, " ").replace(/[.,]$/, "")}
            </span>
          );
        })}
      </div>
    </div>
  );
};

// ---------- clip-jor transitions (8 qisam, lagatar do same nahi) ----------
const JOINS = (plan.joins as [number, string][]).map(([t, k]) => ({ f: S(t), k }));
const joinAt = (f: number) => {
  let best: { f: number; k: string } | null = null;
  for (const j of JOINS) if (Math.abs(f - j.f) <= 7 && (!best || Math.abs(f - j.f) < Math.abs(f - best.f))) best = j;
  return best;
};
const joinWrap = (f: number): React.CSSProperties => {
  const j = joinAt(f);
  if (!j) return {};
  const d = f - j.f; // -7..7
  const k = Math.max(0, 1 - Math.abs(d) / 7);
  const e = k * k * (3 - 2 * k);
  switch (j.k) {
    case "zoom":
      return { transform: `scale(${1 + 0.06 * e})` };
    case "whip":
      return { transform: `translateX(${(d < 0 ? -1 : 1) * 70 * e}px) scale(${1 + 0.04 * e})` };
    case "push":
      return d >= 0 ? { transform: `translateY(${30 * e}px) scale(${1 + 0.03 * e})` } : {};
    case "defocus":
      return { filter: `brightness(${1 - 0.25 * e})` };
    case "spin":
      return { transform: `rotate(${(d < 0 ? -1 : 1) * 1.2 * e}deg) scale(${1 + 0.05 * e})` };
    default:
      return {};
  }
};
const JoinOverlay: React.FC = () => {
  const f = useCurrentFrame();
  const j = joinAt(f);
  if (!j) return null;
  const d = f - j.f;
  const k = Math.max(0, 1 - Math.abs(d) / 7);
  if (j.k === "leak") return <LightLeak at={j.f / V1226_FPS} />;
  if (j.k === "flash") return <AbsoluteFill style={{ background: "#fff", opacity: 0.28 * k * k }} />;
  if (j.k === "fade" && d >= 0 && d < 10)
    return (
      <AbsoluteFill style={{ opacity: Math.pow(1 - d / 10, 2) }}>
        <Freeze frame={j.f - 1}>
          <Speaker />
        </Freeze>
      </AbsoluteFill>
    );
  if (j.k === "echo" && d >= 0 && d < 12)
    // naya: guzra hua frame "ghost" ban kar dobara aata aur phailta hai
    return (
      <AbsoluteFill style={{ opacity: 0.55 * Math.pow(1 - d / 12, 1.5), transform: `scale(${1 + d * 0.012})`, mixBlendMode: "screen", filter: "hue-rotate(-25deg) blur(1px)" }}>
        <Freeze frame={j.f - 1}>
          <Speaker />
        </Freeze>
      </AbsoluteFill>
    );
  if (j.k === "strips" && d >= 0 && d < 11)
    // naya: purana frame 8 pattiyon mein ek ek kar ke girta hai
    return (
      <AbsoluteFill>
        {Array.from({ length: 8 }).map((_, i) => {
          const q = easeOut((d - i * 0.5) / 7);
          return (
            <div key={i} style={{ position: "absolute", left: (i * W) / 8, top: 0, width: W / 8 + 1, height: H, overflow: "hidden", transform: `translateY(${(i % 2 ? -1 : 1) * q * H}px)` }}>
              <div style={{ position: "absolute", left: (-i * W) / 8, top: 0, width: W, height: H }}>
                <Freeze frame={j.f - 1}>
                  <Speaker />
                </Freeze>
              </div>
            </div>
          );
        })}
      </AbsoluteFill>
    );
  if (j.k === "blink" && d >= -5 && d < 6) {
    // v1226 naya: palkein jhapakti hain (neend topic) — upar/neeche se narm kaale parde, 4 frame band, phir khulte
    const c = d < 0 ? easeOut((d + 5) / 5) : 1 - easeOut(d / 6);
    const lid = (H / 2 + 30) * c;
    return (
      <AbsoluteFill>
        <div style={{ position: "absolute", left: -40, right: -40, top: 0, height: lid, background: "#0c0806", borderRadius: "0 0 50% 50% / 0 0 60px 60px" }} />
        <div style={{ position: "absolute", left: -40, right: -40, bottom: 0, height: lid, background: "#0c0806", borderRadius: "50% 50% 0 0 / 60px 60px 0 0" }} />
      </AbsoluteFill>
    );
  }
  if (j.k === "dream" && d >= 0 && d < 12)
    // v1226 naya: purana frame cream bloom + blur mein ghul kar ghayab
    return (
      <AbsoluteFill style={{ opacity: Math.pow(1 - d / 12, 1.6), filter: `blur(${2 + d * 0.9}px) brightness(${1.15 + d * 0.03})`, transform: `scale(${1 + d * 0.006})` }}>
        <Freeze frame={j.f - 1}>
          <Speaker />
        </Freeze>
      </AbsoluteFill>
    );
  if (j.k === "sweep" && d >= -4 && d < 6) {
    // v1226 naya: tirchhi rose + cream patti screen paar karti hai, cut is ke peeche chhupta hai
    const q = easeOut((d + 4) / 10);
    const x = -500 + q * (W + 1000);
    return (
      <AbsoluteFill style={{ overflow: "hidden" }}>
        <div style={{ position: "absolute", left: x - 260, top: -100, width: 260, height: H + 200, background: P.teal, transform: "skewX(-18deg)" }} />
        <div style={{ position: "absolute", left: x - 300, top: -100, width: 40, height: H + 200, background: CREAM, transform: "skewX(-18deg)" }} />
      </AbsoluteFill>
    );
  }
  if (j.k === "iris" && d >= 0 && d < 9) {
    const r = interpolate(d, [0, 9], [30, 120], { ...clamp, easing: Easing.out(Easing.cubic) });
    return <AbsoluteFill style={{ background: "#000", WebkitMaskImage: `radial-gradient(circle at 50% 40%, transparent ${r}%, black ${r + 6}%)`, maskImage: `radial-gradient(circle at 50% 40%, transparent ${r}%, black ${r + 6}%)` }} />;
  }
  return null;
};

// ---------- transitions + grade ----------
const WhiteFlash: React.FC<{ at: number }> = ({ at }) => {
  const f = useCurrentFrame();
  const o = interpolate(f, [S(at) - 1, S(at), S(at) + 2, S(at) + 8], [0, 1, 1, 0], clamp);
  return o > 0 ? <AbsoluteFill style={{ background: "#fff", opacity: o }} /> : null;
};
const LightLeak: React.FC<{ at: number }> = ({ at }) => {
  const f = useCurrentFrame();
  const k = interpolate(f, [S(at) - 8, S(at) + 8], [0, 1], clamp);
  if (k <= 0 || k >= 1) return null;
  const o = Math.sin(k * Math.PI);
  const x = -40 + k * 180;
  return (
    <AbsoluteFill
      style={{
        opacity: o,
        mixBlendMode: "screen",
        background: `radial-gradient(ellipse 60% 120% at ${x}% 50%, rgba(255,240,200,1) 0%, rgba(${AR},0.95) 25%, rgba(255,110,30,0.7) 45%, rgba(${TR},0.45) 70%, rgba(0,0,0,0) 90%)`,
      }}
    />
  );
};
const BlackDip: React.FC<{ from: number; to: number }> = ({ from, to }) => {
  const f = useCurrentFrame();
  const o = interpolate(f, [S(from), S(from) + 3, S(to) - 3, S(to)], [0, 1, 1, 0], clamp);
  return o > 0 ? <AbsoluteFill style={{ background: "#000", opacity: o }} /> : null;
};
// v1226 grade: "moonlight print" — warm cream highlights, rose-brown shadows, halki desat, gehri vignette, static grain
const Grade: React.FC = () => {
  useCurrentFrame();
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <AbsoluteFill style={{ mixBlendMode: "soft-light", opacity: 0.32, background: "linear-gradient(160deg, rgba(255,226,150,0.95) 0%, rgba(128,128,128,0) 48%, rgba(120,40,60,0.9) 100%)" }} />
      <AbsoluteFill style={{ mixBlendMode: "color", opacity: 0.08, background: "#8a6a50" }} />
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 50%, rgba(12,6,4,0.45) 100%)" }} />
      <svg width={W} height={H} style={{ position: "absolute", inset: 0, opacity: 0.05, mixBlendMode: "overlay" }}>
        <filter id="grain">
          <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed={11} />
        </filter>
        <rect width={W} height={H} filter="url(#grain)" />
      </svg>
    </AbsoluteFill>
  );
};

// ---------- end screen ----------
const Subscribe: React.FC = () => {
  const f = useCurrentFrame();
  const inn = spring({ frame: f, fps: V1226_FPS, config: { damping: 12 } });
  const clicked = f > 16;
  const cur = interpolate(f, [0, 14], [80, 0], { ...clamp, easing: easeOut });
  return (
    <div style={{ position: "absolute", left: 140, top: 664, opacity: inn, transform: `scale(${0.8 + 0.2 * inn})` }}>
      <div style={{ display: "flex", alignItems: "center", gap: 10, background: clicked ? "#333" : P.red, color: "#fff", ...cond, fontSize: 20, padding: "6px 16px", borderRadius: 8 }}>{clicked ? "SUBSCRIBED" : "SUBSCRIBE"}</div>
      <svg width={34} height={34} viewBox="0 0 24 24" style={{ position: "absolute", left: 80 + cur, top: 14 + cur * 0.4 }}>
        <path d="M5 3 L19 12 L12 13 L9 20 Z" fill="#fff" stroke="#000" strokeWidth={1.5} />
      </svg>
    </div>
  );
};
const EndScreen: React.FC<{ recap: string[]; next: string[] }> = ({ recap, next }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  return (
    <AbsoluteFill>
      {recap.map((r, i) => (
        <Sequence key={r} from={i * 7} durationInFrames={S(1.4) - i * 7} layout="none">
          <PopIn rot={(i - 1) * 4} style={{ left: 640 + i * 190, top: 250 }}>
            <div style={{ width: 170, height: 110, background: "#fff", padding: 6 }}>
              <div style={{ width: 158, height: 98, position: "relative", overflow: "hidden" }}>
                {i === 2 ? <SunPlate cx={110} cy={40} /> : <GridBg tone={i ? P.teal : P.amber} seed={r} />}
                <div style={{ position: "absolute", left: 6, bottom: 6, background: "#000", color: "#fff", ...cond, fontSize: 16, padding: "2px 6px" }}>{r}</div>
              </div>
            </div>
          </PopIn>
        </Sequence>
      ))}
      <Sequence from={S(1.4)} layout="none">
        <PopIn style={{ left: 610, top: 130 }}>
          <div style={{ ...cond, fontSize: 30, color: P.white, marginBottom: 10 }}>AGLI VIDEO</div>
          <div style={{ width: 560, height: 315, background: "#000", borderRadius: 14, overflow: "hidden", position: "relative", boxShadow: `0 0 0 3px ${P.amber}, 0 25px 60px rgba(0,0,0,0.6)` }}>
            <GridBg tone={P.teal} seed="next" />
            <div style={{ position: "absolute", right: 22, top: 110, width: 140, height: 140, borderRadius: 140, background: "radial-gradient(circle at 35% 35%, #f4f1e6 0%, #c9c4b5 55%, #8d8878 100%)", boxShadow: "0 0 60px rgba(230,230,210,0.45)" }} />
            <div style={{ position: "absolute", inset: 0, background: "linear-gradient(90deg, rgba(0,0,0,0.8) 0%, rgba(0,0,0,0) 65%)" }} />
            <div style={{ position: "absolute", left: 24, top: 80, ...cond, fontSize: 64, lineHeight: 0.95, color: "#fff", textShadow: "0 4px 12px #000" }}>
              {next[0]}
              <br />
              <span style={{ color: P.amber }}>{next[1]}</span>
            </div>
          </div>
          <div style={{ display: "inline-block", marginTop: 12, background: P.amber, color: "#000", ...cond, fontSize: 24, padding: "4px 14px" }}>DEKHO ▶</div>
        </PopIn>
      </Sequence>
      <Sequence from={S(2.0)} layout="none">
        <Subscribe />
      </Sequence>
      <AbsoluteFill style={{ background: "#000", opacity: interpolate(f, [durationInFrames - 12, durationInFrames], [0, 1], clamp) }} />
    </AbsoluteFill>
  );
};

// ---------- music volume ----------
const MUSIC = plan.music as { at: number; dur: number; file: string; vol: number }[];
const SILENCE_HITS = plan.silenceHits as number[];
const musicVolAt = (tAbs: number, m: { at: number; dur: number; vol: number }) => {
  const fadeIn = interpolate(tAbs, [m.at, m.at + 1.5], [0, 1], clamp);
  const fadeOut = interpolate(tAbs, [m.at + m.dur - 1.5, m.at + m.dur], [1, 0], clamp);
  let hit = 1;
  for (const h of SILENCE_HITS) hit = Math.min(hit, interpolate(tAbs, [h - 0.6, h - 0.4, h + 1.2, h + 1.8], [1, 0, 0, 1], clamp));
  // ducking: jab koi bol raha ho to music neeche
  const speaking = CHUNKS.some((c) => tAbs >= c.s - 0.1 && tAbs <= c.e + 0.2);
  return fadeIn * fadeOut * hit * m.vol * (speaking ? 1 : 1.6);
};

// ---------- main ----------
// ================= LEMO beats (OUR_STYLE sec 11) =================
// V1 Caption News: slam captions + freeze + bug + brackets + timecode
const CNBug: React.FC<{ topic: string }> = ({ topic }) => (
  <div style={{ position: "absolute", left: 34, top: 30, display: "flex", alignItems: "stretch", boxShadow: "0 8px 24px rgba(0,0,0,0.5)" }}>
    <div style={{ background: P.amber, color: "#000", fontFamily: "Impact, 'Arial Black', Arial", fontSize: 20, padding: "6px 12px" }}>STRENGTH FILES</div>
    <div style={{ background: "#0b0b0a", color: P.white, ...cond, fontSize: 20, padding: "6px 14px", textTransform: "uppercase" }}>{topic}</div>
  </div>
);
// Kinetic Slam (freeze KHATAM, 2026-12-28): background chalta rehta hai. 8 design variant, har event alag.
const SLAM_EVS = EVENTS.filter((e) => e.kind === "cnslam").map((e) => e.at);
const CNSlam: React.FC<{ ev: Ev }> = ({ ev }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const vi = (SLAM_EVS.indexOf(ev.at) + VSEED) % 8;
  const chunks = ev.lines ?? [ev.title ?? ""];
  const per = Math.max(8, Math.floor((durationInFrames - 6) / chunks.length));
  const idx = Math.min(chunks.length - 1, Math.floor(f / per));
  const lf = f - idx * per;
  const inn = interpolate(f, [0, 8], [0, 1], { ...clamp, easing: easeOut });
  const out = interpolate(f, [durationInFrames - 7, durationInFrames], [1, 0], clamp);
  const words = chunks[idx].split(" ");
  const hi = (ev.hi ?? "").toLowerCase();
  const wipe = interpolate(lf, [5, 12], [0, 1], { ...clamp, easing: easeOut });
  const A = vi % 2 ? P.teal : P.amber, B = vi % 2 ? P.amber : P.teal;
  const ARx = vi % 2 ? TR : AR;
  // ---- background: 8 tarah ka chalta motion ----
  const bgs = [
    <AbsoluteFill key="0" style={{ background: `radial-gradient(circle at ${50 + 20 * Math.sin(f / 30)}% ${45 + 10 * Math.cos(f / 25)}%, rgba(${ARx},0.35) 0%, ${P.char} 60%)` }} />,
    <AbsoluteFill key="1" style={{ background: P.char, backgroundImage: `repeating-linear-gradient(${-30 + f * 0.15}deg, rgba(${ARx},0.10) 0 22px, transparent 22px 64px)` }} />,
    <AbsoluteFill key="2" style={{ background: P.char, backgroundImage: `linear-gradient(rgba(${ARx},0.14) 1px, transparent 1px), linear-gradient(90deg, rgba(${ARx},0.14) 1px, transparent 1px)`, backgroundSize: "56px 56px", backgroundPosition: `${f * 0.8}px ${f * 0.5}px` }} />,
    <AbsoluteFill key="3" style={{ background: `conic-gradient(from ${f * 0.9}deg at 50% 55%, ${P.char}, rgba(${ARx},0.28), ${P.char}, rgba(${ARx},0.18), ${P.char})` }} />,
    <AbsoluteFill key="4" style={{ background: `linear-gradient(${120 + f * 0.3}deg, ${P.navySolid} 0%, ${P.char} 55%, rgba(${ARx},0.35) 100%)` }} />,
    <AbsoluteFill key="5" style={{ background: P.char }}>{Array.from({ length: 6 }).map((_, i) => { const r = ((f * 6 + i * 140) % 840); return <div key={i} style={{ position: "absolute", left: W / 2 - r, top: H / 2 - r, width: r * 2, height: r * 2, borderRadius: "50%", border: `2px solid rgba(${ARx},${0.35 * (1 - r / 840)})` }} />; })}</AbsoluteFill>,
    <AbsoluteFill key="6" style={{ background: P.char }}>{Array.from({ length: 28 }).map((_, i) => <div key={i} style={{ position: "absolute", left: (i * 137) % W, top: (H + 40 - ((f * (2 + (i % 4)) + i * 53) % (H + 80))), width: 6 + (i % 3) * 4, height: 6 + (i % 3) * 4, borderRadius: i % 2 ? 2 : 10, background: i % 3 ? `rgba(${ARx},0.5)` : "rgba(255,255,255,0.25)", transform: `rotate(${f * 2 + i * 20}deg)` }} />)}</AbsoluteFill>,
    <AbsoluteFill key="7" style={{ background: P.char }}><div style={{ position: "absolute", left: -200 + ((f * 9) % (W + 400)), top: 0, width: 260, height: H, background: `linear-gradient(90deg, transparent, rgba(${ARx},0.22), transparent)`, transform: "skewX(-18deg)" }} /><div style={{ position: "absolute", inset: 0, backgroundImage: `radial-gradient(rgba(255,255,255,0.08) 1px, transparent 1px)`, backgroundSize: "22px 22px" }} /></AbsoluteFill>,
  ];
  // ---- entry motion: har variant alag ----
  const k = spring({ frame: lf, fps: V1226_FPS, config: { damping: 13, mass: 0.7 } });
  const ent = [
    `scale(${1.35 - 0.35 * k})`, `translateY(${(1 - k) * 120}px)`, `translateX(${(1 - k) * -220}px)`, `perspective(900px) rotateX(${(1 - k) * 70}deg)`,
    `scale(${0.6 + 0.4 * k})`, `translateX(${(1 - k) * 220}px) skewX(${(1 - k) * -12}deg)`, `translateY(${(1 - k) * -110}px)`, `scale(${1 + 0.4 * (1 - k)}) rotate(${(1 - k) * -4}deg)`,
  ][vi];
  const font = ["Impact, 'Arial Black', Arial", FONT, "'Arial Black', Arial", "Georgia, serif", "Impact, 'Arial Black', Arial", FONT, "'Arial Black', Arial", "Impact, 'Arial Black', Arial"][vi];
  const blur = vi === 4 ? Math.max(0, (1 - k) * 14) : 0;
  const hiStyle = (on: boolean): React.CSSProperties => {
    if (!on) return {};
    switch (vi) {
      case 0: case 4: return {}; // box wipe neeche
      case 1: case 5: return { color: A };
      case 2: return { color: "transparent", WebkitTextStroke: `3px ${A}` };
      case 3: return { color: A, fontStyle: "italic" };
      case 6: return { color: P.white, textShadow: `0 0 ${18 * wipe}px ${A}, 0 0 ${40 * wipe}px ${A}` };
      default: return { color: A };
    }
  };
  return (
    <AbsoluteFill style={{ opacity: out * inn }}>
      {ev.img ? <><ImgPlate img={ev.img} /><AbsoluteFill style={{ background: `linear-gradient(180deg, rgba(${NR},0.35), rgba(${NR},0.82))` }} /></> : bgs[vi]}
      {/* chhoti tag (topic) — har variant ki jagah alag */}
      <div style={{ position: "absolute", ...(vi % 3 === 0 ? { left: 40, top: 34 } : vi % 3 === 1 ? { right: 40, top: 34 } : { left: W / 2 - 160, top: 60, width: 320, textAlign: "center" }), opacity: inn }}>
        <span style={{ background: A, color: P.ink, ...cond, fontSize: 22, padding: "6px 14px", borderRadius: [0, 20, 4, 0, 30, 2, 8, 0][vi], textTransform: "uppercase", letterSpacing: 2 }}>{ev.label ?? ""}</span>
      </div>
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", textAlign: "center" }}>
        <div style={{ transform: ent, filter: blur ? `blur(${blur}px)` : undefined, maxWidth: 1160, lineHeight: 1.04 }}>
          {words.map((w, i) => {
            const isHi = !!hi && hi.split(" ").includes(w.toLowerCase().replace(/[.,?!:]/g, ""));
            const stag = vi === 1 || vi === 6 ? interpolate(lf, [i * 1.5, i * 1.5 + 6], [0, 1], clamp) : 1;
            return (
              <span key={i} style={{ position: "relative", display: "inline-block", margin: "0 12px", fontFamily: font, fontSize: vi === 3 ? 96 : 104, color: P.white, textShadow: "0 6px 22px rgba(0,0,0,0.65)", textTransform: vi === 3 ? "none" : "uppercase", opacity: stag, transform: `translateY(${(1 - stag) * 30}px)`, ...hiStyle(isHi) }}>
                {isHi && (vi === 0 || vi === 4) ? <span style={{ position: "absolute", left: -10, right: -10, top: 10, bottom: 4, background: A, clipPath: `inset(0 ${(1 - wipe) * 100}% 0 0)`, zIndex: -1, borderRadius: vi === 4 ? 14 : 0 }} /> : null}
                {isHi && (vi === 1 || vi === 5 || vi === 7) ? <span style={{ position: "absolute", left: 0, bottom: -6, height: 8, width: `${wipe * 100}%`, background: B, borderRadius: 4 }} /> : null}
                {isHi && vi === 3 ? <svg style={{ position: "absolute", left: -24, top: -14, overflow: "visible" }} width="100%" height="100%"><ellipse cx="50%" cy="55%" rx="58%" ry="62%" fill="none" stroke={B} strokeWidth={4} strokeDasharray={600} strokeDashoffset={600 * (1 - wipe)} /></svg> : null}
                <span style={{ position: "relative", color: isHi && (vi === 0 || vi === 4) && wipe > 0.5 ? P.ink : undefined }}>{w}</span>
              </span>
            );
          })}
        </div>
        {ev.sub ? <div style={{ marginTop: 26, fontFamily: FONT, fontSize: 24, color: "rgba(255,255,255,0.85)", letterSpacing: 3 + vi % 3, textTransform: "uppercase", opacity: interpolate(f, [8, 16], [0, 1], clamp) }}>{ev.sub}</div> : null}
      </AbsoluteFill>
      {/* frame lines: variant ke hisaab se */}
      {vi % 4 === 2 ? <div style={{ position: "absolute", left: 60, right: 60, top: 120, height: 3, background: A, transform: `scaleX(${inn})` }} /> : null}
      {vi % 4 === 2 ? <div style={{ position: "absolute", left: 60, right: 60, bottom: 160, height: 3, background: B, transform: `scaleX(${inn})` }} /> : null}
    </AbsoluteFill>
  );
};
// V1 Compare split (AFWAH | SACH) with counter roll
const CNSplit: React.FC<{ ev: Ev }> = ({ ev }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const drop = interpolate(f, [0, 8], [0, 1], { ...clamp, easing: easeOut });
  const open = interpolate(f, [6, 16], [0, 1], { ...clamp, easing: easeOut });
  const out = interpolate(f, [durationInFrames - 6, durationInFrames], [1, 0], clamp);
  const a = ev.from ?? 7, b = ev.value ?? 4;
  const n = interpolate(f, [14, 40], [a, b], { ...clamp, easing: easeOut });
  const imgs = ev.imgs ?? [];
  const half = (i: number, lbl: string, val: string, tint: boolean) => (
    <div style={{ position: "absolute", left: i ? W / 2 + 2 : 0, top: 0, width: W / 2 - 2, height: H, overflow: "hidden", clipPath: `inset(${(1 - open) * 50}% 0 ${(1 - open) * 50}% 0)` }}>
      <div style={{ position: "absolute", inset: 0, filter: tint ? "saturate(0.2) sepia(0.5) hue-rotate(-30deg) brightness(0.6)" : "brightness(0.75)" }}>
        {imgs[i] ? <Img src={staticFile(`v1226img/${imgs[i]}.jpg`)} style={{ width: "100%", height: "100%", objectFit: "cover", transform: `scale(${1.03 + f * 0.0005})` }} /> : null}
      </div>
      <div style={{ position: "absolute", inset: 0, background: tint ? "rgba(140,10,10,0.35)" : "rgba(0,0,0,0.25)" }} />
      <div style={{ position: "absolute", left: 40, top: 110, background: tint ? P.red : P.amber, color: tint ? "#fff" : "#000", fontFamily: "Impact, 'Arial Black', Arial", fontSize: 30, padding: "4px 16px" }}>{lbl}</div>
      <div style={{ position: "absolute", left: 0, right: 0, top: 230 + Math.max(0, 150 - Math.min(150, 1050 / Math.max(1, String(val).length))) / 2, textAlign: "center", fontFamily: "Impact, 'Arial Black', Arial", fontSize: Math.min(150, 1050 / Math.max(1, String(val).length)), color: P.white, textShadow: "0 8px 30px #000" }}>{val}</div>
      <div style={{ position: "absolute", left: 30, right: 30, top: 430, textAlign: "center", ...cond, fontSize: 40, color: P.white, textTransform: "uppercase", textShadow: "0 4px 14px #000" }}>{(ev.lines ?? [])[i]}</div>
    </div>
  );
  return (
    <AbsoluteFill style={{ background: "#0b0b0a", opacity: out }}>
      {half(0, ev.tags?.[0] ?? "AFWAH", ev.vals?.[0] ?? `${a}`, true)}
      {half(1, ev.tags?.[1] ?? "SACH", ev.vals?.[1] ?? `${Math.round(n)}`, false)}
      <div style={{ position: "absolute", left: W / 2 - 2, top: 0, width: 4, height: H * drop, background: P.amber, boxShadow: `0 0 18px ${P.amber}` }} />
      <CNBug topic={ev.label ?? "AI ALERT"} />
    </AbsoluteFill>
  );
};
// V1 Ledger card: dark ruled card, bada counter, dashed path + red cross
const CNLedger: React.FC<{ ev: Ev }> = ({ ev }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const x = interpolate(f, [0, 10], [700, 0], { ...clamp, easing: easeOut });
  const out = interpolate(f, [durationInFrames - 7, durationInFrames], [1, 0], clamp);
  const v = ev.value ?? 0;
  const n = interpolate(f, [8, 30], [ev.from ?? 0, v], { ...clamp, easing: easeOut });
  const dash = interpolate(f, [12, 34], [0, 1], clamp);
  const cross = interpolate(f, [32, 40], [0, 1], clamp);
  return (
    <div style={{ position: "absolute", left: 800 + x, top: 110, width: 440, opacity: out }}>
      {[0, 1, 2, 3].map((i) => <div key={i} style={{ position: "absolute", left: -120 - i * 40, top: 60 + i * 50, width: 100 + i * 30, height: 3, background: `rgba(${AR},0.5)`, opacity: interpolate(f, [0, 10, 14], [1, 1, 0], clamp) }} />)}
      <div style={{ background: "#151512", border: "1px solid rgba(255,255,255,0.12)", boxShadow: "0 24px 60px rgba(0,0,0,0.6)", padding: "20px 20px 22px 70px", position: "relative", backgroundImage: "repeating-linear-gradient(180deg, transparent 0 39px, rgba(255,255,255,0.07) 39px 40px)" }}>
        <div style={{ position: "absolute", left: 46, top: 0, bottom: 0, width: 2, background: P.red }} />
        <div style={{ position: "absolute", left: 52, top: 0, bottom: 0, width: 2, background: P.red }} />
        <div style={{ ...cond, fontSize: 24, color: P.amber, letterSpacing: 3, textTransform: "uppercase" }}>{ev.label}</div>
        <div style={{ fontFamily: "Impact, 'Arial Black', Arial", fontSize: 130, color: P.white, lineHeight: 1.05 }}>{Number.isInteger(v) ? Math.round(n).toLocaleString("en-US") : n.toFixed(1)}{String(v).length + (ev.hi ?? "").length > 8 ? <div style={{ fontSize: 44, color: P.amber }}>{ev.hi}</div> : <span style={{ fontSize: 44, color: P.amber, marginLeft: 12 }}>{ev.hi}</span>}</div>
        <div style={{ fontFamily: FONT, fontSize: 24, color: "rgba(255,255,255,0.85)" }}>{ev.sub}</div>
        <svg viewBox="0 0 500 60" width={340} height={42} style={{ marginTop: 10 }}>
          <path d="M5 40 C 120 0, 260 60, 420 20" stroke={P.amber} strokeWidth={3} fill="none" strokeDasharray="10 8" pathLength={1} style={{ strokeDasharray: `${dash} 1` }} />
          <g transform="translate(450 22)" opacity={ev.tone === "red" ? cross : 0}><line x1={-16} y1={-16} x2={16} y2={16} stroke={P.red} strokeWidth={6} /><line x1={16} y1={-16} x2={-16} y2={16} stroke={P.red} strokeWidth={6} /></g>
        </svg>
      </div>
    </div>
  );
};
// V3 Live Countdown Split: near-black grid, live clock, cells grow on spoken words, live transcript
const CDClock: React.FC<{ secs: number }> = ({ secs }) => {
  const s = Math.floor(secs);
  const str = `00:${String(Math.floor(s / 60)).padStart(2, "0")}:${String(s % 60).padStart(2, "0")}`;
  const sub = secs % 1;
  return (
    <div>
      <div style={{ display: "flex", gap: 2 }}>
        {str.split("").map((c, i) => {
          const isLast = i >= str.length - 2;
          const drop = isLast ? interpolate(sub, [0, 0.12], [-14, 0], clamp) : 0;
          return <span key={i} style={{ ...cond, fontSize: 92, color: P.white, width: c === ":" ? 26 : 52, textAlign: "center", display: "inline-block", transform: `translateY(${drop}px)` }}>{c}</span>;
        })}
      </div>
      <div style={{ display: "flex", gap: 4, marginTop: 6 }}>
        {Array.from({ length: 10 }).map((_, i) => <div key={i} style={{ width: 36, height: 8, background: i < sub * 10 ? "#FF5B1F" : "rgba(255,255,255,0.15)" }} />)}
      </div>
    </div>
  );
};
const CDGrid: React.FC<{ ev: Ev; words: Word[] }> = ({ ev, words }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const t = ev.at + f / V1226_FPS;
  const secs = Math.max(0, f / V1226_FPS - (ev.from ?? 0)) * (ev.speed ?? 1);
  const OR = "#FF5B1F";
  const cellsAt = ev.cellsAt ?? [];
  const imgs = ev.imgs ?? [];
  const nImg = cellsAt.filter((c) => t >= c).length;
  const out = interpolate(f, [durationInFrames - 8, durationInFrames], [1, 0], clamp);
  const M = 24, G = 8;
  // layout: left big column = speaker cell (+ img cells grow in a grid on right), bottom-left clock, right-bottom transcript
  const rightX = M + 560 + G, rightW = W - rightX - M, topH = 430;
  const cols = nImg <= 1 ? 1 : 2, rows = Math.max(1, Math.ceil(nImg / cols));
  const cw = (rightW - (cols - 1) * G) / cols, ch = (topH - (rows - 1) * G) / rows;
  const tw = words.filter((w) => w.s >= ev.at - 0.05 && w.s < t && w.s < ev.at + ev.dur).slice(-16);
  const cell = (x: number, y: number, w: number, h: number, flashFrom: number, children: React.ReactNode, chip: string, synced: boolean, key: string) => {
    const fl = interpolate(t - flashFrom, [0, 0.2], [1, 0], clamp);
    const grow = interpolate(t - flashFrom, [0, 0.34], [0, 1], { ...clamp, easing: easeOut });
    return (
      <div key={key} style={{ position: "absolute", left: x, top: y, width: w * grow, height: h, overflow: "hidden", border: `1px solid ${fl > 0.05 ? OR : "rgba(255,255,255,0.18)"}`, boxShadow: fl > 0.05 ? `0 0 0 ${2 * fl}px ${OR}` : undefined }}>
        <div style={{ position: "absolute", left: 0, top: 0, width: w, height: h }}>{children}</div>
        <div style={{ position: "absolute", left: 10, top: 10, display: "flex", alignItems: "center", gap: 6, background: "rgba(0,0,0,0.7)", padding: "3px 8px", fontFamily: "Consolas, monospace", fontSize: 13, color: P.white }}>
          <span style={{ width: 8, height: 8, borderRadius: 8, background: synced ? OR : "#888" }} />{chip}
        </div>
      </div>
    );
  };
  return (
    <AbsoluteFill style={{ background: "#06080A", opacity: out }}>
      {cell(M, M, 560, topH, ev.at - 1, (
        <div style={{ width: 560, height: topH, overflow: "hidden", position: "relative" }}>
          <div style={{ position: "absolute", left: -360, top: -100, width: W, height: H, transform: "scale(0.9)", transformOrigin: "50% 40%" }}>
            <SpeakerVideo offset={S(ev.at)} />
          </div>
        </div>
      ), "CAM 1 STUDIO", true, "spk")}
      {imgs.slice(0, nImg).map((im, i) => {
        const c = i % cols, r = Math.floor(i / cols);
        return cell(rightX + c * (cw + G), M + r * (ch + G), cw, ch, cellsAt[i], <Img src={staticFile(`v1226img/${im}.jpg`)} style={{ width: cw, height: ch, objectFit: "cover", filter: "saturate(0.85)" }} />, "ARCHIVE · NOT SYNCED", false, "im" + i);
      })}
      {nImg === 0 ? cell(rightX, M, rightW, topH, ev.at - 1, <div style={{ width: rightW, height: topH, display: "flex", alignItems: "center", justifyContent: "center", ...cond, fontSize: 60, color: "rgba(255,255,255,0.25)" }}>{ev.title}</div>, "STANDBY", false, "sb") : null}
      {cell(M, M + topH + G, 560, H - topH - G - 2 * M, ev.at - 1, (
        <div style={{ padding: "42px 24px 0" }}>
          <div style={{ fontFamily: "Consolas, monospace", fontSize: 14, color: OR, letterSpacing: 2 }}>{ev.label ?? "ULTI SE PEHLE"}</div>
          <CDClock secs={secs} />
        </div>
      ), "T+ LIVE", true, "clk")}
      {cell(rightX, M + topH + G, rightW, H - topH - G - 2 * M, ev.at - 1, (
        <div style={{ padding: "42px 22px 0" }}>
          <div style={{ display: "flex", alignItems: "center", gap: 8, fontFamily: "Consolas, monospace", fontSize: 14, color: OR }}>
            <span style={{ width: 10, height: 10, borderRadius: 10, background: P.red, opacity: f % 30 < 18 ? 1 : 0.3 }} />NARRATOR
          </div>
          <div style={{ fontFamily: FONT, fontSize: 26, color: P.white, marginTop: 8, lineHeight: 1.3 }}>
            {tw.map((w) => w.text).join(" ")}<span style={{ display: "inline-block", width: 12, height: 24, background: P.white, marginLeft: 4, opacity: f % 20 < 10 ? 1 : 0 }} />
          </div>
        </div>
      ), "TRANSCRIPT", true, "tr")}
    </AbsoluteFill>
  );
};
// Character face card (AI buzurg) — naam aate hi side mein
const FaceCard: React.FC<{ ev: Ev }> = ({ ev }) => (
  <PopIn rot={ev.side === "L" ? -2 : 2} style={{ left: ev.side === "L" ? 60 : 900, top: 90 }}>
    <div style={{ width: 300, background: P.navySolid, border: `2px solid ${P.amber}`, boxShadow: "0 20px 50px rgba(0,0,0,0.6)" }}>
      <Img src={staticFile(`v1226img/${ev.img}.jpg`)} style={{ width: 300, height: 300, objectFit: "cover", display: "block" }} />
      <div style={{ padding: "8px 14px" }}>
        <div style={{ ...cond, fontSize: 30, color: P.amber, textTransform: "uppercase" }}>{ev.title}</div>
        <div style={{ fontFamily: FONT, fontSize: 16, color: P.white }}>{ev.sub}</div>
      </div>
    </div>
  </PopIn>
);

// ================= v1215 ke graphics + DEPTH (v1226 naya) =================
// 1) ECHO: speaker ke peeche rehte "ghost" saaye (sirf tasveer; aawaz untouched)
const EchoFx: React.FC<{ ev: Ev }> = ({ ev }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const k = interpolate(f, [0, 8, durationInFrames - 8, durationInFrames], [0, 1, 1, 0], clamp);
  const off = S(ev.at);
  return (
    <AbsoluteFill>
      {[1, 2].map((n) => (
        <AbsoluteFill key={n} style={{ opacity: k * (n === 1 ? 0.42 : 0.26), mixBlendMode: "screen", transform: `translateX(${(n === 1 ? -1 : 1) * 110 * k}px) scale(${1 + 0.05 * n * k})`, filter: n === 1 ? "sepia(1) saturate(3) hue-rotate(120deg)" : "sepia(1) saturate(3) hue-rotate(-10deg)" }}>
          <SpeakerVideo offset={Math.max(0, off - n * 9)} />
        </AbsoluteFill>
      ))}
      <AbsoluteFill style={{ opacity: 0.16 * k, backgroundImage: "repeating-linear-gradient(0deg, rgba(0,0,0,0.9) 0 2px, transparent 2px 5px)" }} />
      <div style={{ position: "absolute", left: 40, top: 118, display: "flex", alignItems: "center", gap: 12, opacity: k, whiteSpace: "nowrap" }}>
        <svg width={44} height={44} viewBox="0 0 44 44" style={{ transform: `rotate(${-f * 7}deg)` }}>
          <path d="M22 6 A16 16 0 1 1 7 16" fill="none" stroke={P.amber} strokeWidth={5} strokeLinecap="round" />
          <path d="M1 18 L8 8 L15 19 Z" fill={P.amber} />
        </svg>
        <div style={{ position: "relative", ...cond, fontSize: 34, color: P.white, letterSpacing: 2 }}>
          <span style={{ position: "absolute", left: -7 * k, color: P.teal, opacity: 0.6 }}>{ev.title}</span>
          <span style={{ position: "absolute", left: 7 * k, color: P.amber, opacity: 0.45 }}>{ev.title}</span>
          <span style={{ position: "relative" }}>{ev.title}</span>
        </div>
      </div>
    </AbsoluteFill>
  );
};
// 2) PEHCHAN / YAAD meter
const MemoryMeter: React.FC<{ ev: Ev }> = ({ ev }) => {
  const f = useCurrentFrame();
  const t = ev.at + f / V1226_FPS;
  const st = ev.states ?? [];
  let i = 0;
  while (i + 1 < st.length && st[i + 1][0] <= t) i++;
  const prev = st[Math.max(0, i - 1)];
  const e = easeOut((t - st[i][0]) / 0.5);
  const row = (name: string, col: 1 | 2) => {
    const on = st[i][col] === 1;
    const v = i === 0 ? st[i][col] * e : prev[col] + (st[i][col] - prev[col]) * e;
    const c = on ? P.teal : P.red;
    return (
      <div style={{ marginTop: 18 }}>
        <div style={{ display: "flex", justifyContent: "space-between", ...cond, fontSize: 30, color: P.white }}>
          <span>{name}</span>
          <span style={{ color: c }}>{on ? "MAUJOOD" : "GHAYAB"}</span>
        </div>
        <div style={{ display: "flex", gap: 4, marginTop: 6 }}>
          {Array.from({ length: 16 }).map((_, n) => (
            <div key={n} style={{ width: 19, height: 24, background: n < Math.max(0.06, v) * 16 ? c : "rgba(255,255,255,0.12)", boxShadow: n < v * 16 ? `0 0 8px ${c}88` : undefined }} />
          ))}
        </div>
      </div>
    );
  };
  return (
    <PopIn style={{ left: 826, top: 130 }}>
      <div style={{ width: 364, background: `rgba(${NR},0.9)`, borderTop: `5px solid ${P.amber}`, padding: "16px 20px 24px", boxSizing: "content-box", boxShadow: "0 20px 50px rgba(0,0,0,0.6)" }}>
        <div style={{ ...cond, fontSize: 22, color: P.amber, letterSpacing: 2 }}>{ev.title}</div>
        {row("PEHCHAN", 1)}
        {row("YAAD", 2)}
      </div>
    </PopIn>
  );
};
// 3) BLUEPRINT MATCH: do alag tasveerein, upar ek hi naqsha
const Plan2D: React.FC<{ k: number; col: string }> = ({ k, col }) => {
  const L = { fill: "none", stroke: col, strokeWidth: 4, pathLength: 1, strokeDasharray: `${k} 1` } as const;
  return (
    <svg viewBox="0 0 600 400" width="100%" height="100%" style={{ filter: `drop-shadow(0 0 7px ${col})` }}>
      <path d="M40 40 H560 V360 H340 M260 360 H40 V40" {...L} />
      <path d="M260 360 A80 80 0 0 1 340 280" {...L} />
      <rect x={62} y={120} width={80} height={170} {...L} />
      <path d="M220 40 V56 H380 V40" {...L} />
      <circle cx={505} cy={95} r={28} {...L} />
      <rect x={235} y={150} width={130} height={80} {...L} />
    </svg>
  );
};
const Blueprint: React.FC<{ ev: Ev }> = ({ ev }) => {
  const f = useCurrentFrame();
  const t = ev.at + f / V1226_FPS;
  const [a2, am] = ev.cellsAt ?? [ev.at + 1, ev.at + 3];
  const two = easeOut((t - a2) / 0.5);
  const m = ease((t - am) / 0.9);
  const draw = interpolate(f, [6, 34], [0, 1], clamp);
  const draw2 = easeOut((t - a2 - 0.2) / 0.9);
  const cw = 560;
  const card = (i: number, x: number, o: number, d: number) => (
    <div style={{ position: "absolute", left: x, top: 120, width: cw, opacity: o }}>
      <div style={{ width: cw, height: 380, position: "relative", overflow: "hidden", border: "2px solid rgba(255,255,255,0.25)" }}>
        <Img src={staticFile(`v1226img/${ev.imgs?.[i]}.jpg`)} style={{ width: "100%", height: "100%", objectFit: "cover", filter: `brightness(${0.95 - 0.35 * m}) saturate(${1 - 0.5 * m})`, transform: `scale(${1.04 + f * 0.0003})` }} />
        <div style={{ position: "absolute", inset: 0 }}>
          <Plan2D k={Math.max(0, d)} col={m > 0.6 ? P.amber : P.teal} />
        </div>
      </div>
      <div style={{ display: "inline-block", marginTop: -2, background: i ? P.amber : P.teal, color: "#000", ...cond, fontSize: 24, padding: "4px 14px" }}>{ev.lines?.[i]}</div>
    </div>
  );
  const x0 = interpolate(two, [0, 1], [360, 50]);
  const x1 = 670;
  return (
    <AbsoluteFill>
      <GridBg tone={P.teal} seed="bp" />
      {card(0, x0, 1, draw)}
      {card(1, x1 + (1 - two) * 400, two, draw2)}
      {m > 0 ? (
        <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-start" }}>
          <div style={{ position: "absolute", top: 262, opacity: m, transform: `scale(${1.6 - 0.6 * m}) rotate(-5deg)`, border: `7px solid ${P.amber}`, background: "rgba(10,14,20,0.82)", color: P.amber, fontFamily: "Impact, 'Arial Black', Arial", fontSize: 70, padding: "4px 28px" }}>{ev.title}</div>
        </AbsoluteFill>
      ) : null}
    </AbsoluteFill>
  );
};
// 4) SATIATE: ek lafz baar baar likha jata hai, phir ajnabi lagne lagta hai
const Satiate: React.FC<{ ev: Ev }> = ({ ev }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const n0 = ev.n0 ?? 1;
  const n1 = ev.n1 ?? 33;
  const n = Math.round(interpolate(f, [8, durationInFrames - 10], [n0, n1], clamp));
  return (
    <AbsoluteFill style={{ background: "#efe9d9", overflow: "hidden" }}>
      <AbsoluteFill style={{ backgroundImage: "repeating-linear-gradient(180deg, transparent 0 59px, rgba(40,80,140,0.28) 59px 61px)", transform: "translateY(22px)" }} />
      <div style={{ position: "absolute", left: 92, top: 0, width: 3, height: H, background: "rgba(200,40,40,0.5)" }} />
      <div style={{ position: "absolute", left: 120, top: 36, width: 1130, display: "flex", flexWrap: "wrap" }}>
        {Array.from({ length: n }).map((_, i) => {
          const w = Math.max(0, (i - 8) / 25);
          const r = (a: string) => random(`${a}${i}`) - 0.5;
          return (
            <span key={i} style={{ width: 280, height: 61, fontFamily: "Georgia, 'Times New Roman', serif", fontStyle: "italic", fontSize: 44, color: i === n - 1 ? "#b3261e" : "#1d2b4a", transform: `rotate(${r("a") * (3 + w * 26)}deg) skewX(${r("b") * w * 60 + Math.sin(f / 9 + i) * w * 8}deg) scale(${1 + r("c") * w * 0.5})`, filter: `blur(${w * 1.6}px)`, letterSpacing: w * 8 * (r("d") + 0.4) }}>
              darwaza
            </span>
          );
        })}
      </div>
      <div style={{ position: "absolute", right: 44, bottom: 36, background: "#101318", color: P.amber, fontFamily: "Impact, 'Arial Black', Arial", fontSize: 78, padding: "4px 24px" }}>
        {n}
        <span style={{ ...cond, fontSize: 26, color: P.white, marginLeft: 10 }}>BAAR</span>
      </div>
    </AbsoluteFill>
  );
};
// 5) AGE CURVE
const AgeCurve: React.FC<{ ev: Ev }> = ({ ev }) => {
  const f = useCurrentFrame();
  const t = ev.at + f / V1226_FPS;
  const [p, d] = ev.cellsAt ?? [ev.at + 1, ev.at + 4];
  const X = (age: number) => 130 + ((age - 5) / 75) * 1030;
  const Y = (v: number) => 560 - v * 380;
  const val = (a: number) => (a < 20 ? Math.exp(-Math.pow((a - 20) / 8, 2)) : 0.1 + 0.9 * Math.exp(-Math.pow((a - 20) / 24, 2)));
  const end = t < d ? interpolate(t, [p - 0.8, p + 1.6], [5, 25], clamp) : interpolate(t, [d, d + 2.4], [25, 80], clamp);
  let path = "";
  for (let a = 5; a <= end; a += 0.5) path += `${a === 5 ? "M" : "L"}${X(a).toFixed(1)} ${Y(val(a)).toFixed(1)} `;
  const band = interpolate(t, [p, p + 0.6], [0, 1], clamp);
  return (
    <AbsoluteFill>
      <GridBg tone={P.amber} seed="age" />
      <div style={{ position: "absolute", left: 60, top: 44, ...cond, fontSize: 48, color: P.white }}>{ev.title}</div>
      <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
        <rect x={X(15)} y={180} width={(X(25) - X(15)) * band} height={380} fill={`rgba(${AR},0.22)`} />
        <line x1={120} y1={560} x2={1180} y2={560} stroke="rgba(255,255,255,0.6)" strokeWidth={3} />
        {[10, 15, 25, 40, 55, 70].map((a) => (
          <text key={a} x={X(a)} y={590} fill={a === 15 || a === 25 ? P.amber : "#fff"} fontFamily={FONT} fontWeight={700} fontSize={24} textAnchor="middle">{a}</text>
        ))}
        <path d={path} fill="none" stroke={t < d ? P.amber : P.teal} strokeWidth={8} strokeLinecap="round" strokeLinejoin="round" style={{ filter: `drop-shadow(0 0 10px ${P.amber})` }} />
        <circle cx={X(end)} cy={Y(val(end))} r={11 + Math.sin(f / 4) * 2} fill="#fff" />
        <text x={X(20)} y={165} fill={P.amber} opacity={band} fontFamily={FONT} fontWeight={700} fontSize={34} textAnchor="middle">15 - 25 SAAL: SAB SE ZYADA</text>
        <text x={X(62)} y={400} fill={P.teal} opacity={interpolate(t, [d + 1.2, d + 1.8], [0, 1], clamp)} fontFamily={FONT} fontWeight={700} fontSize={34} textAnchor="middle">BUDHAPA: KAM</text>
        <text x={1180} y={150} fill="rgba(255,255,255,0.55)" fontFamily={FONT} fontSize={17} textAnchor="end">Khaka: andaza samjhane ke liye, asal data points nahi</text>
      </svg>
    </AbsoluteFill>
  );
};
// 6) LOOP: do cheezein ek doosre ko barhati hain
// v1226 NAYA: RouteMap — kai raaste ek markaz (dimagh) tak; har raasta bolte lafz par jalta hai. 8 variant (VSEED).
// ---------- v1226 NAYA: Pressure Gauge (BP dial) -- 8 variant VSEED se ----------
// vals = har stage ki value (mmHg), lines = har stage ka label, cellsAt = stage kab badle. title/sub upar.
const PressureGauge: React.FC<{ ev: Ev }> = ({ ev }) => {
  const f = useCurrentFrame();
  const t = ev.at + f / V1226_FPS;
  const vi = (VSEED + 5) % 8;
  const dial = vi % 4; // 0 semicircle 1 270-arc 2 vertical tube 3 horizontal bar
  const ticks = vi >= 4; // dense ticks vs segments
  const vals = (ev.vals ?? ["120"]).map(Number), lines = ev.lines ?? [], at = ev.cellsAt ?? [ev.at];
  const MAX = Math.max(500, ...vals);
  let i = 0;
  while (i + 1 < at.length && at[i + 1] <= t) i++;
  const prev = i === 0 ? 0 : vals[i - 1];
  const k = easeOut((t - at[i]) / 0.9);
  const shake = vals[i] > 300 && k > 0.9 ? Math.sin(f * 2.3) * 0.006 : 0;
  const v = prev + (vals[i] - prev) * k;
  const fr = v / MAX + shake;
  const zc = (x: number) => (x < 140 ? P.teal : x < 200 ? P.amber : P.red);
  const inn = spring({ frame: f, fps: V1226_FPS, config: { damping: 14 } });
  const out = interpolate(f, [ev.dur * V1226_FPS - 8, ev.dur * V1226_FPS], [1, 0], clamp);
  const cx = dial <= 1 ? 470 : W / 2, cy = dial === 1 ? 370 : 430, R = 210;
  const a0 = dial === 1 ? -225 : -180, a1 = dial === 1 ? 45 : 0;
  const ang = (x: number) => ((a0 + (a1 - a0) * Math.min(1.02, x)) * Math.PI) / 180;
  const arc = (x0: number, x1: number, r: number) => {
    const p0 = [cx + Math.cos(ang(x0)) * r, cy + Math.sin(ang(x0)) * r], p1 = [cx + Math.cos(ang(x1)) * r, cy + Math.sin(ang(x1)) * r];
    return `M${p0[0]} ${p0[1]} A ${r} ${r} 0 ${(x1 - x0) * (a1 - a0) > 180 ? 1 : 0} 1 ${p1[0]} ${p1[1]}`;
  };
  const zones: [number, number, string][] = [[0, 140, P.teal], [140, 200, P.amber], [200, MAX, P.red]];
  const big = <div style={{ ...cond, fontSize: 104, color: zc(v), lineHeight: 1, textShadow: `0 0 30px ${zc(v)}66` }}>{Math.round(v)}<span style={{ fontSize: 40, color: P.white, marginLeft: 10 }}>mmHg</span></div>;
  return (
    <AbsoluteFill style={{ opacity: out }}>
      <GridBg tone={zc(v)} seed="gauge" />
      <div style={{ position: "absolute", top: 30, width: W, textAlign: "center", transform: `scale(${inn})` }}>
        <div style={{ ...cond, fontSize: 26, letterSpacing: 4, color: P.amber }}>{ev.sub}</div>
        <div style={{ ...cond, fontSize: 52, color: P.white }}>{ev.title}</div>
      </div>
      {dial <= 1 ? (
        <>
          <svg width={W} height={H} style={{ position: "absolute", inset: 0, transform: `scale(${inn})`, transformOrigin: `${cx}px ${cy}px` }}>
            {zones.map(([z0, z1, c], n) => <path key={n} d={arc(z0 / MAX, z1 / MAX, R)} stroke={c} strokeOpacity={0.3} strokeWidth={ticks ? 14 : 34} fill="none" />)}
            <path d={arc(0, Math.max(0.001, fr), R)} stroke={zc(v)} strokeWidth={ticks ? 14 : 34} fill="none" strokeLinecap={ticks ? "round" : "butt"} />
            {Array.from({ length: ticks ? 51 : 11 }).map((_, n) => {
              const x = n / (ticks ? 50 : 10), a = ang(x), l = ticks ? (n % 5 ? 14 : 30) : 30;
              return <line key={n} x1={cx + Math.cos(a) * (R - 30)} y1={cy + Math.sin(a) * (R - 30)} x2={cx + Math.cos(a) * (R - 30 - l)} y2={cy + Math.sin(a) * (R - 30 - l)} stroke="rgba(255,255,255,0.6)" strokeWidth={n % 5 ? 2 : 4} />;
            })}
            <line x1={cx} y1={cy} x2={cx + Math.cos(ang(fr)) * (R - 40)} y2={cy + Math.sin(ang(fr)) * (R - 40)} stroke={P.white} strokeWidth={8} strokeLinecap="round" />
            <circle cx={cx} cy={cy} r={18} fill={zc(v)} />
          </svg>
          <div style={{ position: "absolute", left: cx + R + 50, top: cy - (dial === 1 ? 60 : 120) }}>{big}</div>
        </>
      ) : dial === 2 ? (
        <div style={{ position: "absolute", left: 300, top: 190, display: "flex", gap: 60, alignItems: "flex-end" }}>
          <div style={{ width: 110, height: 300, borderRadius: 55, border: "4px solid rgba(255,255,255,0.5)", position: "relative", overflow: "hidden", background: "rgba(0,0,0,0.4)" }}>
            <div style={{ position: "absolute", bottom: 0, width: "100%", height: `${Math.min(100, fr * 100)}%`, background: `linear-gradient(0deg, ${P.teal}, ${zc(v)})` }} />
          </div>
          <div style={{ paddingBottom: 20 }}>{big}</div>
        </div>
      ) : (
        <div style={{ position: "absolute", left: 140, top: 230, width: 1000 }}>
          <div style={{ display: "flex", gap: 4 }}>
            {Array.from({ length: 40 }).map((_, n) => { const x = ((n + 0.5) / 40) * MAX; return <div key={n} style={{ flex: 1, height: 90, background: n / 40 < fr ? zc(x) : "rgba(255,255,255,0.1)", transform: `skewX(${ticks ? -12 : 0}deg)` }} />; })}
          </div>
          <div style={{ marginTop: 30, textAlign: "center" }}>{big}</div>
        </div>
      )}
      <div style={{ position: "absolute", top: 160, width: W, display: "flex", justifyContent: "center", gap: 24 }}>
        {lines.map((l, n) => (
          <div key={n} style={{ ...cond, fontSize: 28, padding: "8px 18px", color: n === i ? "#000" : P.white, background: n === i ? zc(vals[n]) : "rgba(255,255,255,0.1)", opacity: n <= i ? 1 : 0.35, borderRadius: ticks ? 30 : 4 }}>{l}</div>
        ))}
      </div>
    </AbsoluteFill>
  );
};

const RouteMap: React.FC<{ ev: Ev }> = ({ ev }) => {
  const f = useCurrentFrame();
  const t = ev.at + f / V1226_FPS;
  const vi = (VSEED + 3) % 8;
  const shape = vi % 4; // 0 circle 1 square 2 diamond 3 pill
  const curvy = vi >= 4;
  const hubR = vi % 2 ? 0.5 : 0.56;
  const cx = W * hubR, cy = H * 0.45;
  const lines = ev.lines ?? [], at = ev.cellsAt ?? [], imgs = ev.imgs ?? [];
  const n = lines.length;
  const inn = spring({ frame: f, fps: V1226_FPS, config: { damping: 15 } });
  const out = interpolate(f, [ev.dur * V1226_FPS - 8, ev.dur * V1226_FPS], [1, 0], clamp);
  const ang = (i: number) => ((vi % 3) * 20 - 135 + (i * 270) / Math.max(1, n - 1)) * (Math.PI / 180);
  const R = 285;
  const pos = (i: number) => [cx + Math.cos(ang(i)) * R * 1.25, cy + Math.sin(ang(i)) * R * 0.6] as const;
  const rad = shape === 0 ? "50%" : shape === 3 ? 60 : 6;
  const cols = [P.amber, P.teal, P.amber, P.teal, P.red];
  return (
    <AbsoluteFill style={{ opacity: out }}>
      <GridBg tone={P.teal} seed="route" />
      <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
        {lines.map((_, i) => {
          const [x, y] = pos(i);
          const on = interpolate(t - (at[i] ?? 1e9), [0, 0.6], [0, 1], { ...clamp, easing: easeOut });
          const mx = (x + cx) / 2 + (curvy ? (i % 2 ? 60 : -60) : 0), my = (y + cy) / 2 + (curvy ? -50 : 0);
          const d = `M${x} ${y} Q ${mx} ${my} ${cx} ${cy}`;
          return (
            <g key={i}>
              <path d={d} fill="none" stroke="rgba(255,255,255,0.12)" strokeWidth={4} />
              <path d={d} fill="none" stroke={cols[i % cols.length]} strokeWidth={7} pathLength={1} strokeDasharray="1 1" strokeDashoffset={1 - on} />
              {on > 0.99 ? <circle r={9} fill="#fff"><animateMotion dur="1s" repeatCount="indefinite" path={d} /></circle> : null}
            </g>
          );
        })}
      </svg>
      {lines.map((l, i) => {
        const [x, y] = pos(i);
        const on = interpolate(t - (at[i] ?? 1e9), [0, 0.35], [0, 1], { ...clamp, easing: easeOut });
        const c = cols[i % cols.length];
        return (
          <div key={i} style={{ position: "absolute", left: x - 105, top: y - 78, width: 210, textAlign: "center", opacity: 0.35 + 0.65 * on, transform: `scale(${(0.85 + 0.15 * on) * inn})${shape === 2 ? " rotate(0deg)" : ""}` }}>
            <div style={{ width: 120, height: 120, margin: "0 auto", borderRadius: rad, overflow: "hidden", border: `4px solid ${on > 0.5 ? c : "rgba(255,255,255,0.3)"}`, transform: shape === 2 ? "rotate(45deg)" : undefined, boxShadow: on > 0.5 ? `0 0 26px ${c}` : undefined, background: "#111" }}>
              {imgs[i] ? <Img src={staticFile(`v1226img/${imgs[i]}.jpg`)} style={{ width: "100%", height: "100%", objectFit: "cover", transform: shape === 2 ? "rotate(-45deg) scale(1.45)" : undefined }} /> : null}
            </div>
            <div style={{ ...cond, marginTop: 10, fontSize: 26, color: on > 0.5 ? c : P.white, background: "rgba(0,0,0,0.6)", padding: "2px 8px", display: "inline-block" }}>{i + 1}. {l}</div>
          </div>
        );
      })}
      <div style={{ position: "absolute", left: cx - 95, top: cy - 95, width: 190, height: 190, borderRadius: shape === 1 ? 18 : "50%", background: `radial-gradient(circle, ${P.red} 0%, #300 75%)`, border: `5px solid ${P.white}`, display: "flex", alignItems: "center", justifyContent: "center", transform: `scale(${inn * (1 + 0.04 * Math.sin(f * 0.25))})`, boxShadow: `0 0 ${40 + 20 * Math.sin(f * 0.25)}px ${P.red}` }}>
        <div style={{ ...cond, fontSize: 30, color: "#fff", textAlign: "center", lineHeight: 1.05 }}>{ev.title}</div>
      </div>
      <div style={{ position: "absolute", left: 40, top: 30, ...cond, fontSize: 30, color: P.amber, letterSpacing: 2 }}>{ev.sub}</div>
    </AbsoluteFill>
  );
};
const LoopFx: React.FC<{ ev: Ev }> = ({ ev }) => {
  const f = useCurrentFrame();
  const a = f * 0.075;
  const inn = spring({ frame: f, fps: V1226_FPS, config: { damping: 14 } });
  const node = (x: number, lbl: string, c: string, ph: number) => (
    <div style={{ position: "absolute", left: x - 170, top: 250, width: 340, textAlign: "center", transform: `scale(${inn * (1 + 0.05 * Math.sin(a + ph) + f * 0.0006)})`, background: c, color: c === P.red ? "#fff" : "#000", fontFamily: "Impact, 'Arial Black', Arial", fontSize: 54, padding: "16px 0", boxShadow: `0 0 ${30 + f * 0.3}px ${c}` }}>{lbl}</div>
  );
  return (
    <AbsoluteFill>
      <GridBg tone={P.red} seed="loop" />
      <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
        <path d="M330 240 C 450 60, 830 60, 950 240" fill="none" stroke={P.amber} strokeWidth={8} strokeDasharray="26 18" strokeDashoffset={-f * 5} />
        <path d="M950 350 C 830 540, 450 540, 330 350" fill="none" stroke={P.red} strokeWidth={8} strokeDasharray="26 18" strokeDashoffset={-f * 5} />
        <path d="M932 212 L962 250 L970 204 Z" fill={P.amber} />
        <path d="M348 378 L318 342 L310 388 Z" fill={P.red} />
      </svg>
      {node(330, ev.lines?.[0] ?? "", P.amber, 0)}
      {node(950, ev.lines?.[1] ?? "", P.red, 3)}
      <div style={{ position: "absolute", left: 0, right: 0, top: 268, textAlign: "center", ...cond, fontSize: 40, color: P.white, letterSpacing: 6 }}>{ev.title}</div>
    </AbsoluteFill>
  );
};
// 7) FORK: video ruki, agla mor kidhar?
const ForkFx: React.FC<{ ev: Ev }> = ({ ev }) => {
  const f = useCurrentFrame();
  const t = ev.at + f / V1226_FPS;
  const [ask, ans] = ev.cellsAt ?? [ev.at + 2, ev.at + 8];
  const q = easeOut((t - ask) / 0.4);
  const left = easeOut((t - ans) / 0.25);
  const move = t < ask ? f * 0.0016 : S(ask - ev.at) * 0.0016;
  const arrow = (dir: 1 | -1, o: number, c: string, s: number) => (
    <svg width={330} height={220} viewBox="0 0 330 220" style={{ position: "absolute", left: dir < 0 ? 110 : 840, top: 215, opacity: o, transform: `scaleX(${-dir}) scale(${s})`, filter: `drop-shadow(0 0 16px ${c})` }}>
      <path d="M10 110 L120 20 V75 H320 V145 H120 V200 Z" fill={c} />
    </svg>
  );
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <AbsoluteFill style={{ transform: `scale(${1.05 + move})`, filter: `grayscale(${q * 0.8}) brightness(${0.9 - 0.4 * q})` }}>
        <Img src={staticFile(`v1226img/${ev.img}.jpg`)} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
      </AbsoluteFill>
      <div style={{ position: "absolute", right: 40, top: 40, background: "rgba(0,0,0,0.75)", color: P.white, fontFamily: "Consolas, monospace", fontSize: 24, padding: "6px 14px" }}>{t < ask - 0.9 ? "PLAY" : "II VIDEO ROKI GAYI"}</div>
      {q > 0 ? (
        <>
          {arrow(-1, q, left > 0 ? P.amber : P.teal, (1 + 0.06 * Math.sin(f / 5)) * (1 + 0.25 * left))}
          {arrow(1, q * (1 - 0.75 * left), P.teal, 1 + 0.06 * Math.sin(f / 5 + 3))}
          <div style={{ position: "absolute", left: 0, right: 0, top: 110, textAlign: "center", fontFamily: "Impact, 'Arial Black', Arial", fontSize: 88, color: P.white, textShadow: "0 6px 24px #000", opacity: q }}>{left > 0 ? "BAAYEN!" : ev.title}</div>
        </>
      ) : null}
    </AbsoluteFill>
  );
};

// 7) DEPTH (v1226 naya): Gehrai Meter. Lift ki tarah zameen ke neeche utarna, har manzil bole gaye lafz par khulti hai
const DepthFx: React.FC<{ ev: Ev }> = ({ ev }) => {
  const f = useCurrentFrame();
  const t = ev.at + f / V1226_FPS;
  const FH = 250;
  const top = 330;
  const rows = ev.lines ?? [];
  const cells = ev.cellsAt ?? [];
  let pos = 0;
  cells.forEach((c) => {
    pos += ease((t - c + 0.35) / 0.8);
  });
  const total = ev.value ?? rows.length;
  const depth = Math.round((pos / Math.max(1, rows.length)) * total);
  const y = 150 * Math.min(1, pos) - pos * FH; // chalti manzil screen ke beech
  return (
    <AbsoluteFill style={{ background: "#0b0e13", overflow: "hidden" }}>
      <div style={{ position: "absolute", left: 0, right: 0, top: 0, transform: `translateY(${y}px)` }}>
        <div style={{ height: top, background: `linear-gradient(180deg,${P.navySolid} 0%,rgba(${TR},0.5) 70%,${P.amber} 100%)` }} />
        <div style={{ position: "absolute", top: top - 12, left: 0, right: 0, height: 16, background: "#33421f" }} />
        <div style={{ position: "absolute", top: top + 4, left: 0, right: 0, height: FH * (rows.length + 3), background: "repeating-linear-gradient(176deg,#2a211a 0 34px,#231b15 34px 70px,#2e251d 70px 96px)" }} />
        {rows.map((r, i) => {
          const on = easeOut((t - (cells[i] ?? ev.at)) / 0.5);
          const img = ev.imgs?.[i];
          return (
            <div key={i} style={{ position: "absolute", left: 250, top: top + 14 + i * FH, width: 780, height: FH - 14, border: "10px solid #6d7178", background: "#15181d", overflow: "hidden" }}>
              {img ? <Img src={staticFile(`v1226img/${img}.jpg`)} style={{ width: "100%", height: "100%", objectFit: "cover", filter: `brightness(${0.18 + 0.72 * on})`, transform: `scale(${1.04 + f * 0.0002})` }} /> : null}
              <div style={{ position: "absolute", left: 0, bottom: 16, background: i % 2 ? P.teal : P.amber, color: "#000", ...cond, fontSize: 34, padding: "5px 18px", opacity: on, transform: `translateX(${(1 - on) * -60}px)` }}>{r}</div>
            </div>
          );
        })}
      </div>
      <div style={{ position: "absolute", right: 70, top: 110, width: 8, height: 440, background: "rgba(255,255,255,0.18)" }}>
        <div style={{ width: 8, height: `${(pos / Math.max(1, rows.length)) * 100}%`, background: P.amber }} />
      </div>
      <div style={{ position: "absolute", right: 96, top: 96 + (pos / Math.max(1, rows.length)) * 400, background: P.navySolid, border: `2px solid ${P.amber}`, color: P.white, ...cond, fontSize: 30, padding: "4px 14px", textAlign: "center" }}>
        {ev.value ? depth : "▼"} <span style={{ color: P.amber, fontSize: 20 }}>{ev.sub}</span>
      </div>
      <div style={{ position: "absolute", left: 40, top: 60, background: P.navy, borderLeft: `6px solid ${P.teal}`, color: P.white, ...cond, fontSize: 32, padding: "8px 18px" }}>{ev.title}</div>
    </AbsoluteFill>
  );
};
// v1226 NAYA: Brain Light-Up scanner. tags = hissay (pfc/amy/acc/ins), vals = shuru ki halat (on/off), cellsAt[i] = us waqt hissa i palat jata hai
const BR: Record<string, [number, number, number, number]> = { pfc: [210, 190, 95, 70], acc: [330, 170, 60, 38], amy: [360, 300, 34, 24], ins: [420, 235, 46, 34] };
const BrainScan: React.FC<{ ev: Ev }> = ({ ev }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const t = ev.at + f / V1226_FPS;
  const fin = interpolate(f, [0, 10], [0, 1], { ...clamp, easing: easeOut });
  const out = interpolate(f, [durationInFrames - 8, durationInFrames], [1, 0], clamp);
  const sweep = interpolate(f, [4, 40], [-0.1, 1.1], clamp);
  const tags = ev.tags ?? [], vals = ev.vals ?? [], cs = ev.cellsAt ?? [], lb = ev.lines ?? [];
  const tone = toneC(ev.tone);
  return (
    <AbsoluteFill style={{ background: "radial-gradient(ellipse at 55% 50%, #12233A 0%, #070B12 75%)", opacity: fin * out }}>
      <AbsoluteFill style={{ backgroundImage: `linear-gradient(rgba(${TR},0.07) 1px, transparent 1px), linear-gradient(90deg, rgba(${TR},0.07) 1px, transparent 1px)`, backgroundSize: "40px 40px" }} />
      <svg width={W} height={H} viewBox="0 0 700 460" style={{ position: "absolute", left: 150, top: 0, transform: `scale(${0.86 + f * 0.0005})`, transformOrigin: "50% 45%" }}>
        <defs>
          <filter id="bglow"><feGaussianBlur stdDeviation="9" /></filter>
          <clipPath id="bclip"><path d="M150,250 C130,150 230,70 360,70 C480,70 570,130 575,225 C580,290 545,330 500,335 C470,380 420,390 385,365 C330,370 250,360 200,330 C165,310 150,285 150,250 Z" /></clipPath>
        </defs>
        <path d="M150,250 C130,150 230,70 360,70 C480,70 570,130 575,225 C580,290 545,330 500,335 C470,380 420,390 385,365 C330,370 250,360 200,330 C165,310 150,285 150,250 Z" fill={`rgba(${TR},0.08)`} stroke={P.teal} strokeWidth={2.5} />
        <path d="M470,340 C500,395 540,390 560,350 C565,330 540,325 505,333" fill={`rgba(${TR},0.06)`} stroke={P.teal} strokeWidth={2} />
        <path d="M420,370 L430,430 L455,430 L450,365" fill="none" stroke={P.teal} strokeWidth={2} />
        <g clipPath="url(#bclip)" stroke={`rgba(${TR},0.35)`} strokeWidth={1.5} fill="none">
          {[0, 1, 2, 3, 4, 5, 6].map((i) => <path key={i} d={`M${170 + i * 58},90 C${200 + i * 58},160 ${150 + i * 58},230 ${190 + i * 58},360`} />)}
          <path d="M170,200 C260,180 380,230 560,190" /><path d="M180,280 C300,250 420,300 560,270" />
        </g>
        {tags.map((k, i) => {
          const r = BR[k] ?? BR.pfc;
          let on = vals[i] === "on";
          if (cs[i] !== undefined && t >= cs[i]) on = !on;
          const flip = cs[i] !== undefined ? interpolate(t - cs[i], [0, 0.5], [0, 1], clamp) : 1;
          const lit = sweep * 700 > r[0] - r[2] ? 1 : 0;
          const glow = on ? 0.35 + 0.65 * flip : 1 - flip * 0.85;
          const col = on ? (ev.tone === "red" ? P.red : P.amber) : "#1B3350";
          return (
            <g key={k} opacity={lit}>
              <ellipse cx={r[0]} cy={r[1]} rx={r[2]} ry={r[3]} fill={col} opacity={on ? glow * (0.8 + 0.2 * Math.sin(f / 6)) : 0.85} filter="url(#bglow)" />
              <ellipse cx={r[0]} cy={r[1]} rx={r[2] * 0.6} ry={r[3] * 0.6} fill={on ? "#FFE3A0" : "#0A1626"} opacity={on ? glow * 0.7 : 0.9} filter="url(#bglow)" />
              {lb[i] ? (() => { const L = k === "pfc" || k === "amy"; const lx = L ? r[0] - r[2] - 14 : r[0] + r[2] + 14; const ly = r[1] + (k === "acc" ? -30 : k === "amy" ? 10 : 0); return (<g><line x1={L ? r[0] - r[2] * 0.6 : r[0] + r[2] * 0.6} y1={r[1]} x2={lx} y2={ly} stroke={P.white} strokeWidth={1.2} opacity={0.8} />
                <text x={lx + (L ? -4 : 4)} y={ly + 6} fill={on ? P.amber : "#8FA6C0"} fontSize={17} fontFamily="Oswald, Arial Narrow, sans-serif" textAnchor={L ? "end" : "start"}>{lb[i]}{on ? "" : " · ANDHERA"}</text></g>); })() : null}
            </g>
          );
        })}
        <rect x={sweep * 700 - 3} y={40} width={6} height={400} fill={P.teal} opacity={sweep < 1.05 ? 0.85 : 0} filter="url(#bglow)" />
        <rect x={sweep * 700 - 1} y={40} width={2} height={400} fill="#BFFFF8" opacity={sweep < 1.05 ? 1 : 0} />
      </svg>
      <div style={{ position: "absolute", left: 40, top: 40, background: P.navy, borderLeft: `6px solid ${tone}`, color: P.white, ...cond, fontSize: 34, padding: "8px 18px" }}>{ev.title}</div>
      {ev.sub ? <div style={{ position: "absolute", left: 46, top: 112, color: tone, ...cond, fontSize: 22, letterSpacing: 2 }}>{ev.sub}</div> : null}
      <div style={{ position: "absolute", right: 40, top: 46, display: "flex", alignItems: "center", gap: 8, fontFamily: "Consolas, monospace", fontSize: 15, color: P.white, background: "rgba(0,0,0,0.55)", padding: "4px 10px" }}>
        <span style={{ width: 10, height: 10, borderRadius: 10, background: P.red, opacity: f % 30 < 18 ? 1 : 0.2 }} />SCAN · LIVE
      </div>
    </AbsoluteFill>
  );
};
// ================= v1226 NAYA: cell ke size wale graphics =================
// SIZE WAR: size ki line, beech wale cells nasl dar nasl mit-te hain. cellsAt = [beech marna shuru, sirf do kinare]
const SizeWar: React.FC<{ ev: Ev }> = ({ ev }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const t = ev.at + f / V1226_FPS;
  const [a, b] = ev.cellsAt ?? [ev.at + 1, ev.at + 3];
  const k = interpolate(t, [a, Math.max(a + 0.6, b)], [0, 1], clamp);
  const inn = interpolate(f, [0, 12], [0, 1], { ...clamp, easing: easeOut });
  const out = interpolate(f, [durationInFrames - 8, durationInFrames], [1, 0], clamp);
  const N = 11;
  const lb = ev.lines ?? ["CHHOTA", "DARMIYANI", "BARA"];
  return (
    <AbsoluteFill style={{ opacity: inn * out }}>
      <GridBg tone={P.teal} seed="sizewar" />
      <div style={{ position: "absolute", left: 40, top: 40, background: P.navy, borderLeft: `6px solid ${P.amber}`, color: P.white, ...cond, fontSize: 36, padding: "8px 18px" }}>{ev.title}</div>
      <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
        <defs>
          <radialGradient id="swA"><stop offset="0%" stopColor="#FFE9BF" /><stop offset="55%" stopColor={P.amber} /><stop offset="100%" stopColor="#7a4a00" /></radialGradient>
          <radialGradient id="swT"><stop offset="0%" stopColor="#D6FFFA" /><stop offset="55%" stopColor={P.teal} /><stop offset="100%" stopColor="#06423c" /></radialGradient>
          <radialGradient id="swG"><stop offset="0%" stopColor="#d9dde3" /><stop offset="60%" stopColor="#8a93a0" /><stop offset="100%" stopColor="#343b45" /></radialGradient>
        </defs>
        <line x1={90} y1={500} x2={90 + 1100 * inn} y2={500} stroke="rgba(255,255,255,0.7)" strokeWidth={4} />
        <circle cx={90} cy={500} r={9} fill={P.amber} /><circle cx={1190} cy={500} r={9} fill={P.teal} opacity={inn} />
        {Array.from({ length: N }).map((_, i) => {
          const u = i / (N - 1);
          const mid = 1 - Math.abs(u - 0.5) * 2; // 1 = bilkul beech
          const die = i === 0 || i === N - 1 ? 0 : interpolate(k, [(1 - mid) * 0.75, (1 - mid) * 0.75 + 0.25], [0, 1], clamp);
          const r = 7 + Math.pow(u, 1.7) * 98;
          const x = 100 + Math.pow(u, 1.25) * 1010;
          const y = 485 - r + Math.sin(f / 14 + i) * 3;
          const fill = i < 3 ? "url(#swA)" : i > N - 3 ? "url(#swT)" : "url(#swG)";
          return (
            <g key={i} opacity={(1 - die) * easeOut((f - i * 1.5) / 10)} transform={`translate(${x} ${y + die * 30}) scale(${1 - die * 0.6})`}>
              <circle r={r} fill={fill} />
              {r > 25 ? <circle cx={r * 0.12} cy={r * 0.05} r={r * 0.3} fill="rgba(0,0,0,0.28)" /> : null}
            </g>
          );
        })}
        {Array.from({ length: 46 }).map((_, i) => {
          const o = interpolate(k, [0.3 + (i / 46) * 0.6, 0.4 + (i / 46) * 0.6], [0, 1], clamp);
          const x = 105 + random("sx" + i) * 270 + Math.sin(f / 10 + i) * 8;
          const y = 190 + random("sy" + i) * 260 + Math.cos(f / 12 + i) * 6;
          return <circle key={"s" + i} cx={x} cy={y} r={7} fill="url(#swA)" opacity={o} />;
        })}
        <text x={90} y={545} fill={P.amber} fontFamily={FONT} fontWeight={700} fontSize={28}>{lb[0]}</text>
        <text x={640} y={545} fill={k > 0.5 ? P.red : "#c3cad3"} fontFamily={FONT} fontWeight={700} fontSize={28} textAnchor="middle">{lb[1]}</text>
        <text x={1190} y={545} fill={P.teal} fontFamily={FONT} fontWeight={700} fontSize={28} textAnchor="end">{lb[2]}</text>
      </svg>
      {k > 0.55 ? <div style={{ position: "absolute", left: 490, top: 300, width: 300, textAlign: "center", color: P.red, border: `6px solid ${P.red}`, background: "rgba(10,14,20,0.8)", fontFamily: "Impact, 'Arial Black', Arial", fontSize: 58, transform: `rotate(-6deg) scale(${1.4 - 0.4 * easeOut((k - 0.55) / 0.2)})`, opacity: easeOut((k - 0.55) / 0.15) }}>{ev.hi ?? "MIT GAYE"}</div> : null}
      <div style={{ position: "absolute", right: 40, top: 44, fontFamily: "Consolas, monospace", fontSize: 26, color: P.amber, background: "rgba(0,0,0,0.6)", padding: "6px 14px" }}>NASL {Math.round(1 + k * 999).toLocaleString("en-US")}</div>
      <div style={{ position: "absolute", left: 40, bottom: 12, fontFamily: FONT, fontSize: 14, color: "rgba(255,255,255,0.55)" }}>Khaka: samjhane ke liye</div>
    </AbsoluteFill>
  );
};
// EGG SCALE: ande ki chaurai mein sperm ke 27 sar ginti ke saath. cellsAt[0] = ginti shuru
const EggScale: React.FC<{ ev: Ev }> = ({ ev }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const t = ev.at + f / V1226_FPS;
  const a = ev.cellsAt?.[0] ?? ev.at + 1;
  const total = ev.value ?? 27;
  const n = Math.floor(interpolate(t, [a, Math.max(a + 0.8, ev.at + ev.dur - 1.2)], [0, total], clamp));
  const inn = spring({ frame: f, fps: V1226_FPS, config: { damping: 16 } });
  const out = interpolate(f, [durationInFrames - 8, durationInFrames], [1, 0], clamp);
  const R = 238, cx = 470, cy = 325, step = (2 * R) / total;
  return (
    <AbsoluteFill style={{ background: "radial-gradient(ellipse at 38% 45%, #14303a 0%, #070B12 78%)", opacity: out }}>
      <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
        <defs><radialGradient id="egg"><stop offset="0%" stopColor="#fff3da" /><stop offset="55%" stopColor="#f0b860" /><stop offset="88%" stopColor="#a86a1c" /><stop offset="100%" stopColor="#5e3a10" /></radialGradient></defs>
        <g transform={`translate(${cx} ${cy}) scale(${inn * (1 + 0.01 * Math.sin(f / 12))})`}>
          <circle r={R + 20} fill="rgba(255,220,160,0.13)" stroke="rgba(255,220,160,0.45)" strokeWidth={2} />
          <circle r={R} fill="url(#egg)" />
          <circle cx={-70} cy={-85} r={48} fill="rgba(120,60,10,0.3)" />
          <line x1={-R} y1={42} x2={R} y2={42} stroke={`rgba(${NR},0.65)`} strokeWidth={2} />
          {Array.from({ length: n }).map((_, i) => (
            <g key={i} transform={`translate(${-R + step * (i + 0.5)} 16)`}>
              <path d={`M0 7 q ${Math.sin(f / 3 + i) * 5} 16 0 34`} stroke={P.navySolid} strokeWidth={1.8} fill="none" />
              <ellipse rx={step * 0.42} ry={step * 0.56} fill={P.navySolid} stroke={P.teal} strokeWidth={1.6} />
            </g>
          ))}
        </g>
      </svg>
      <div style={{ position: "absolute", right: 70, top: 170, width: 400, textAlign: "center" }}>
        <div style={{ ...cond, fontSize: 32, color: P.teal, letterSpacing: 3 }}>{ev.title}</div>
        <div style={{ fontFamily: "Impact, 'Arial Black', Arial", fontSize: 180, lineHeight: 1.05, color: P.amber }}>{n}</div>
        <div style={{ ...cond, fontSize: 32, color: P.white }}>{ev.sub}</div>
      </div>
      <div style={{ position: "absolute", left: 40, bottom: 12, fontFamily: FONT, fontSize: 14, color: "rgba(255,255,255,0.55)" }}>Khaka: anda 0.12 mm, sperm ka sar ~4 micron</div>
    </AbsoluteFill>
  );
};
// GENE BARS: X par kitne gene, Y par kitne bache. cellsAt = [X, Y]; vals = ginti
const GeneBars: React.FC<{ ev: Ev }> = ({ ev }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const t = ev.at + f / V1226_FPS;
  const out = interpolate(f, [durationInFrames - 8, durationInFrames], [1, 0], clamp);
  const v = (ev.vals ?? ["900", "55"]).map(Number);
  const mx = Math.max(...v);
  return (
    <AbsoluteFill style={{ opacity: out }}>
      <GridBg tone={P.amber} seed="bars" />
      <div style={{ position: "absolute", left: 40, top: 40, background: P.navy, borderLeft: `6px solid ${P.amber}`, color: P.white, ...cond, fontSize: 36, padding: "8px 18px" }}>{ev.title}</div>
      {v.map((n, i) => {
        const k = easeOut((t - (ev.cellsAt?.[i] ?? ev.at)) / 0.9);
        const c = i ? P.red : P.teal;
        return (
          <div key={i} style={{ position: "absolute", left: 120, top: 180 + i * 180, opacity: Math.min(1, k * 3) }}>
            <div style={{ display: "flex", alignItems: "center", gap: 24 }}>
              <div style={{ fontFamily: "Impact, 'Arial Black', Arial", fontSize: 130, width: 90, color: c, lineHeight: 1 }}>{(ev.tags ?? ["X", "Y"])[i]}</div>
              <div style={{ width: Math.max(8, 640 * (n / mx) * k), height: 74, background: c, boxShadow: `0 0 24px ${c}77` }} />
              <div style={{ fontFamily: "Impact, 'Arial Black', Arial", fontSize: 82, color: P.white }}>{Math.round(n * k)}<span style={{ ...cond, fontSize: 28, color: c, marginLeft: 12 }}>{(ev.lines ?? [])[i]}</span></div>
            </div>
          </div>
        );
      })}
    </AbsoluteFill>
  );
};
// ================= v1226 NAYA: research paper + charts + aankhon ka ishara =================
// PAPER: asli paper ka title/journal/DOI; nateeja hamare alfaaz mein, marker se highlight. cellsAt[0] = marker shuru
const PaperCard: React.FC<{ ev: Ev }> = ({ ev }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const t = ev.at + f / V1226_FPS;
  const inn = spring({ frame: f, fps: V1226_FPS, config: { damping: 18 } });
  const out = interpolate(f, [durationInFrames - 8, durationInFrames], [1, 0], clamp);
  const m = ease((t - (ev.cellsAt?.[0] ?? ev.at + 0.9)) / 0.9);
  const mark = ev.tone === "red" ? "rgba(224,38,47,0.38)" : `rgba(${AR},0.62)`;
  const bar = (w: number, i: number) => <div key={i} style={{ height: 9, width: `${w}%`, background: "#c9c8c2", borderRadius: 3, marginTop: 11 }} />;
  return (
    <AbsoluteFill style={{ opacity: out }}>
      <GridBg tone={toneC(ev.tone)} seed={ev.title ?? "p"} />
      <div style={{ position: "absolute", left: 190, top: 34, width: 900, height: 700, transform: `translateY(${(1 - inn) * 500}px) rotate(${-1.6 + 0.8 * Math.min(1, f / 150)}deg) scale(${1 + f * 0.00025})`, background: "linear-gradient(180deg,#fbfaf5,#efede4)", boxShadow: "0 30px 80px rgba(0,0,0,0.65)", padding: "30px 54px", boxSizing: "border-box", color: "#1a1a1a", fontFamily: "Georgia, 'Times New Roman', serif" }}>
        <div style={{ display: "flex", justifyContent: "space-between", borderBottom: "3px solid #1a1a1a", paddingBottom: 9, fontSize: 24, fontWeight: 700 }}>
          <span>{ev.sub}</span><span style={{ fontFamily: FONT, fontSize: 18, color: "#666", alignSelf: "flex-end" }}>RESEARCH PAPER</span>
        </div>
        <div style={{ fontSize: 38, lineHeight: 1.16, fontWeight: 700, marginTop: 18 }}>{ev.title}</div>
        <div style={{ fontSize: 20, color: "#444", marginTop: 11, fontStyle: "italic" }}>{ev.by}</div>
        {[100, 96].map(bar)}
        <div style={{ marginTop: 20, fontFamily: FONT, fontSize: 18, letterSpacing: 2, color: "#777" }}>NATEEJA (AASAN ALFAAZ MEIN)</div>
        <div style={{ marginTop: 6, fontSize: 40, lineHeight: 1.38, fontWeight: 700 }}>
          <span style={{ backgroundImage: `linear-gradient(${mark},${mark})`, backgroundRepeat: "no-repeat", backgroundSize: `${m * 100}% 82%`, backgroundPosition: "0 60%", padding: "0 6px" }}>{ev.lines?.[0]}</span>
        </div>
        {[98, 100, 93, 97].map(bar)}
      </div>
      <div style={{ position: "absolute", left: 14, bottom: 10, fontFamily: FONT, fontSize: 13, color: "rgba(255,255,255,0.8)", background: "rgba(0,0,0,0.5)", padding: "2px 8px" }}>doi: {ev.hi} · khaka, asal safha nahi</div>
    </AbsoluteFill>
  );
};
// PCT: fisad/ginti ka bar chart. vals = numbers, lines = naam, tags[0] = unit, cellsAt = har bar kab
const PctChart: React.FC<{ ev: Ev }> = ({ ev }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const t = ev.at + f / V1226_FPS;
  const out = interpolate(f, [0, 8, durationInFrames - 8, durationInFrames], [0, 1, 1, 0], clamp);
  const v = (ev.vals ?? []).map(Number);
  const full = ev.value ?? Math.max(...v);
  const cols = [P.amber, P.teal, P.red];
  return (
    <AbsoluteFill style={{ opacity: out }}>
      <GridBg tone={toneC(ev.tone)} seed={ev.title ?? "c"} />
      <div style={{ position: "absolute", left: 90, top: 56, borderLeft: `6px solid ${toneC(ev.tone)}`, background: P.navy, color: P.white, ...cond, fontSize: 40, padding: "8px 20px" }}>{ev.title}</div>
      <div style={{ position: "absolute", left: 90, right: 90, top: v.length > 1 ? 150 : 210 }}>
        {v.map((n, i) => {
          const k = easeOut((t - (ev.cellsAt?.[i] ?? ev.at + 0.3)) / 1.0);
          const c = ev.tone === "red" && i === 0 ? P.red : cols[i % 3];
          return (
            <div key={i} style={{ marginBottom: 34, opacity: Math.min(1, 0.25 + k * 3) }}>
              <div style={{ display: "flex", justifyContent: "space-between", alignItems: "flex-end" }}>
                <span style={{ ...cond, fontSize: 38, color: P.white }}>{ev.lines?.[i]}</span>
                <span style={{ fontFamily: "Impact, 'Arial Black', Arial", fontSize: 92, lineHeight: 1, color: c === P.red ? "#ff5a61" : c }}>{Math.round(n * k)}{ev.tags?.[0] ?? "%"}</span>
              </div>
              <div style={{ marginTop: 8, height: 50, background: "rgba(255,255,255,0.10)", borderRadius: 6, overflow: "hidden" }}>
                <div style={{ width: `${(n / full) * 100 * k}%`, height: "100%", background: c, borderRadius: 6 }} />
              </div>
            </div>
          );
        })}
      </div>
      {ev.sub ? <div style={{ position: "absolute", left: 14, bottom: 10, fontFamily: FONT, fontSize: 15, color: "rgba(255,255,255,0.8)", background: "rgba(0,0,0,0.5)", padding: "2px 8px" }}>{ev.sub}</div> : null}
    </AbsoluteFill>
  );
};
// DOTS: itne logon mein se kitne. value = kul, n1 = roshan, cellsAt[0] = kab roshan
const DotPeople: React.FC<{ ev: Ev }> = ({ ev }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const t = ev.at + f / V1226_FPS;
  const out = interpolate(f, [0, 8, durationInFrames - 8, durationInFrames], [0, 1, 1, 0], clamp);
  const N = ev.value ?? 36, on = ev.n1 ?? 6, per = N > 10 ? 12 : N;
  const sz = N > 10 ? 78 : 170, gap = (W - 180) / per;
  return (
    <AbsoluteFill style={{ opacity: out }}>
      <GridBg tone={P.teal} seed="dots" />
      <div style={{ position: "absolute", left: 90, top: 50, borderLeft: `6px solid ${P.amber}`, background: P.navy, color: P.white, ...cond, fontSize: 40, padding: "8px 20px" }}>{ev.title}</div>
      <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
        {Array.from({ length: N }).map((_, i) => {
          const pop = easeOut((f - i * (N > 10 ? 0.7 : 4)) / 9);
          const lit = i < on ? easeOut((t - (ev.cellsAt?.[0] ?? ev.at + 1.2) - i * 0.07) / 0.3) : 0;
          const x = 90 + gap * ((i % per) + 0.5), y = (N > 10 ? 190 : 210) + Math.floor(i / per) * 125, q = sz / 100;
          return (
            <g key={i} transform={`translate(${x} ${y}) scale(${q * pop * (1 + lit * 0.14)})`} fill={lit > 0.5 ? P.amber : "#4a5a70"}>
              <circle cx={0} cy={16} r={19} /><path d="M-32 96 C-32 54 -20 42 0 42 C20 42 32 54 32 96 Z" />
            </g>
          );
        })}
      </svg>
      {ev.sub ? <div style={{ position: "absolute", left: 14, bottom: 10, fontFamily: FONT, fontSize: 15, color: "rgba(255,255,255,0.8)", background: "rgba(0,0,0,0.5)", padding: "2px 8px" }}>{ev.sub}</div> : null}
    </AbsoluteFill>
  );
};
// EOG: band palkon ke peeche aankhein baayein-daayein; neeche machine ki lakeer. cellsAt = har harkat ka waqt (baayein, daayein, ...), hi = jawab
const EyeSignal: React.FC<{ ev: Ev }> = ({ ev }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const t = ev.at + f / V1226_FPS;
  const out = interpolate(f, [0, 8, durationInFrames - 8, durationInFrames], [0, 1, 1, 0], clamp);
  const cs = ev.cellsAt ?? [];
  const pos = (u: number) => { let p = 0; cs.forEach((c, i) => { p += ((i % 2 ? 1 : -1) - p) * ease((u - c) / 0.22); }); const l = cs[cs.length - 1] ?? 1e9; return p * (1 - ease((u - l - 0.55) / 0.3)); };
  const x = pos(t);
  const n = cs.filter((c) => t >= c).length;
  const pts = Array.from({ length: 240 }).map((_, i) => { const u = t - (239 - i) * 0.02; return `${90 + i * 4.6},${520 - (u < ev.at ? 0 : pos(u) * 52) + Math.sin(i * 1.7 + f) * 2}`; }).join(" ");
  const eye = (cx: number) => (
    <g transform={`translate(${cx} 255)`}>
      <ellipse rx={178} ry={98} fill="#8d5f49" /><ellipse rx={178} ry={98} fill="url(#lidg)" />
      <ellipse cx={x * 62} cy={6} rx={74} ry={66} fill="#c08a6c" opacity={0.75} filter="url(#soft)" />
      <path d="M-172 26 Q0 122 172 26" fill="none" stroke="#24140e" strokeWidth={8} strokeLinecap="round" />
      {Array.from({ length: 13 }).map((_, i) => { const u = -1 + i / 6; return <line key={i} x1={u * 158} y1={74 - u * u * 44} x2={u * 184} y2={106 - u * u * 48} stroke="#24140e" strokeWidth={4} />; })}
    </g>
  );
  return (
    <AbsoluteFill style={{ opacity: out, background: "radial-gradient(ellipse at 50% 35%, #15324a 0%, #060a11 78%)" }}>
      <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
        <defs><filter id="soft"><feGaussianBlur stdDeviation="14" /></filter><linearGradient id="lidg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#3b241b" stopOpacity="0.8" /><stop offset="1" stopColor="#a87358" stopOpacity="0.4" /></linearGradient></defs>
        {eye(400)}{eye(880)}
        <rect x={80} y={440} width={1120} height={150} rx={10} fill="rgba(0,0,0,0.55)" stroke={`rgba(${TR},0.4)`} />
        <polyline points={pts} fill="none" stroke={P.teal} strokeWidth={4} />
      </svg>
      <div style={{ position: "absolute", left: 40, top: 36, borderLeft: `6px solid ${P.teal}`, background: P.navy, color: P.white, ...cond, fontSize: 34, padding: "6px 18px" }}>{ev.title}</div>
      {n > 0 && x * x > 0.1 ? <div style={{ position: "absolute", left: x < 0 ? 60 : undefined, right: x < 0 ? undefined : 60, top: 366, ...cond, fontSize: 46, color: P.amber }}>{x < 0 ? "◀ BAAYEIN" : "DAAYEIN ▶"}</div> : null}
      <div style={{ position: "absolute", left: 0, right: 0, top: 362, textAlign: "center", fontFamily: "Impact, 'Arial Black', Arial", fontSize: 58, color: P.white }}>{ev.hi && Math.floor(n / 2) > 0 ? `${Math.floor(n / 2)}` : ""}</div>
      <div style={{ position: "absolute", left: 14, bottom: 10, fontFamily: FONT, fontSize: 14, color: "rgba(255,255,255,0.6)" }}>Khaka: samjhane ke liye</div>
    </AbsoluteFill>
  );
};
// ---------- v1226 NAYA: SleepTrace — lab machine ki 3 lakeerein (DIMAGH / DIL / SAANS), cell par ek saath spike. 8 variant VSEED se ----------
const SleepTrace: React.FC<{ ev: Ev }> = ({ ev }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const t = ev.at + f / V1226_FPS;
  const vi = (VSEED + 5) % 8;
  const paper = vi % 2 === 0; // cream graph paper ya dark monitor
  const step = vi % 4 >= 2; // stepped ya smooth lakeer
  const hits = ev.cellsAt ?? [];
  const out = interpolate(f, [0, 8, durationInFrames - 8, durationInFrames], [0, 1, 1, 0], clamp);
  const names = ev.lines ?? ["DIMAGH", "DIL", "SAANS"];
  const cols = [P.amber, P.red, P.teal];
  const amp = (u: number, ch: number) => {
    let a = 0;
    for (const h of hits) { const d = u - h - ch * 0.12; if (d > 0) a += Math.exp(-d * 3.2) * (ch === 0 ? 1 : ch === 1 ? 0.75 : 0.55); }
    return a;
  };
  const X0 = 210, X1 = 1180, N = 220;
  const ink = paper ? "#1d140f" : CREAM;
  return (
    <AbsoluteFill style={{ opacity: out, background: paper ? CREAM : "#120b08" }}>
      <AbsoluteFill style={{ backgroundImage: `linear-gradient(${paper ? "rgba(200,80,90,0.14)" : "rgba(245,235,221,0.06)"} 1px, transparent 1px), linear-gradient(90deg, ${paper ? "rgba(200,80,90,0.14)" : "rgba(245,235,221,0.06)"} 1px, transparent 1px)`, backgroundSize: "32px 32px" }} />
      <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
        {names.map((nm, ch) => {
          const y0 = 230 + ch * 150;
          const pts = Array.from({ length: N }).map((_, i) => {
            const u = t - (N - 1 - i) * 0.018;
            const base = ch === 0 ? Math.sin(i * 1.3 + u * 9) * 5 + Math.sin(i * 0.37) * 4 : ch === 1 ? (i % 22 === 0 ? -18 : 0) + Math.sin(i * 0.5) * 2 : Math.sin(u * 2.2 + i * 0.05) * 14;
            const sp = amp(u, ch) * (ch === 0 ? 90 : 60) * Math.sin(i * (ch === 0 ? 2.1 : 1.2));
            const y = y0 + base + sp;
            return `${X0 + (i / (N - 1)) * (X1 - X0)},${step ? Math.round(y / 6) * 6 : y}`;
          }).join(" ");
          return (
            <g key={ch}>
              <text x={40} y={y0 + 8} fill={cols[ch]} style={{ fontFamily: FONT, fontWeight: 700, fontSize: 28, letterSpacing: 3 }}>{nm}</text>
              <polyline points={pts} fill="none" stroke={cols[ch]} strokeWidth={4} strokeLinejoin="round" />
              <circle cx={X1} cy={Number(pts.split(" ").pop()!.split(",")[1])} r={7} fill={cols[ch]} />
            </g>
          );
        })}
      </svg>
      <div style={{ position: "absolute", left: 40, top: 40, display: "flex", alignItems: "center", gap: 14 }}>
        <div style={{ width: 16, height: 16, borderRadius: 8, background: P.red, opacity: Math.floor(f / 15) % 2 ? 1 : 0.3 }} />
        <div style={{ ...cond, fontSize: 34, color: ink, letterSpacing: 2 }}>{ev.title}</div>
        {ev.sub ? <div style={{ background: P.amber, color: P.ink, ...cond, fontSize: 18, padding: "2px 10px", borderRadius: 14 }}>{ev.sub}</div> : null}
      </div>
      {hits.some((h) => t >= h && t < h + 1.6) ? <div style={{ position: "absolute", right: 60, top: 40, background: P.red, color: "#fff", ...cond, fontSize: 30, padding: "4px 16px", transform: `rotate(-3deg)` }}>{ev.hi ?? "JHATKA!"}</div> : null}
      <div style={{ position: "absolute", left: 14, bottom: 10, fontFamily: FONT, fontSize: 14, color: paper ? "rgba(0,0,0,0.5)" : "rgba(255,255,255,0.5)" }}>Khaka: samjhane ke liye</div>
    </AbsoluteFill>
  );
};


// CONTRAST RULE (user 2027-01-01): halki (cream/white) zameen par lakeer/text hamesha gehra kaala; halke rang sirf gehri zameen par
// ---------- v1226 NAYA: CycleWave — poori raat ka neend jhoola (hypnogram). value 0 = 5 cycles (har cycle ke sire par "JAAGE" pin, cell par jalta); value 1 = do neendein (pehli / beech mein jaag / doosri). Chaand ka nishan waqt ke saath chalta. 8 variant VSEED se ----------
const CycleWave: React.FC<{ ev: Ev }> = ({ ev }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const t = ev.at + f / V1226_FPS;
  const vi = (VSEED + 2) % 8;
  const paper = vi % 2 === 1;
  const step = vi % 4 >= 2;
  const area = vi >= 4;
  const split = (ev.value ?? 0) === 1;
  const hits = ev.cellsAt ?? [];
  const out = interpolate(f, [0, 9, durationInFrames - 8, durationInFrames], [0, 1, 1, 0], clamp);
  const X0 = 130, X1 = 1170, YT = 175, YB = 465;
  const depth = (u: number) => {
    // u: 0..1 raat. 0 = jaag (upar), 1 = gehri (neeche)
    if (split) {
      if (u > 0.44 && u < 0.58) return 0.02;
      const v = u <= 0.44 ? u / 0.44 : (u - 0.58) / 0.42;
      const k = u <= 0.44 ? 1 : 0.7;
      return Math.max(0.05, Math.sin(Math.PI * Math.min(1, v * 2) * 0.5) * k * (0.8 + 0.2 * Math.cos(v * 12)) * (v > 0.9 ? (1 - v) * 10 : 1));
    }
    const c = u * 5; const ph = c % 1; const n = Math.floor(c);
    const deep = Math.max(0.35, 1 - n * 0.16);
    const dd = Math.sin(Math.PI * ph) * deep;
    return Math.max(0.03, dd);
  };
  const reveal = interpolate(f, [4, Math.min(durationInFrames - 10, 4 + 2.2 * V1226_FPS)], [0, 1], clamp);
  const N = 260;
  const pts: [number, number][] = Array.from({ length: N }).map((_, i) => {
    const u = i / (N - 1);
    let y = YT + depth(u) * (YB - YT);
    if (step) y = YT + Math.round(((y - YT) / (YB - YT)) * 5) / 5 * (YB - YT);
    return [X0 + u * (X1 - X0), y];
  });
  const shown = pts.slice(0, Math.max(2, Math.floor(N * reveal)));
  const d = shown.map((p, i) => `${i ? "L" : "M"}${p[0].toFixed(1)},${p[1].toFixed(1)}`).join(" ");
  const ink = paper ? "#1b1420" : CREAM;
  const grid = paper ? "rgba(60,40,90,0.12)" : "rgba(255,255,255,0.06)";
  const tops = split ? [0.51] : [0.2, 0.4, 0.6, 0.8];
  const lit = (k: number) => hits[k] !== undefined && t >= hits[k];
  const hours = ["10", "11", "12", "1", "2", "3", "4", "5", "6"];
  const last = shown[shown.length - 1];
  const zones = split ? [["PEHLI NEEND", 0.22], ["JAAG", 0.51], ["DOOSRI NEEND", 0.79]] as [string, number][] : [];
  return (
    <AbsoluteFill style={{ opacity: out, background: paper ? CREAM : `radial-gradient(ellipse at 50% 0%, rgba(${TR},0.18), #0a0714 70%)` }}>
      <AbsoluteFill style={{ backgroundImage: `linear-gradient(${grid} 1px, transparent 1px), linear-gradient(90deg, ${grid} 1px, transparent 1px)`, backgroundSize: "40px 40px" }} />
      <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
        {["JAAG", "HALKI", "GEHRI"].map((l, i) => (
          <g key={l}>
            <line x1={X0} x2={X1} y1={YT + i * (YB - YT) / 2} y2={YT + i * (YB - YT) / 2} stroke={ink} strokeOpacity={0.18} strokeDasharray="6 8" />
            <text x={X0 - 14} y={YT + i * (YB - YT) / 2 + 8} textAnchor="end" fill={i === 0 ? P.amber : ink} fillOpacity={i === 0 ? 1 : 0.7} style={{ fontFamily: FONT, fontWeight: 700, fontSize: 20, letterSpacing: 2 }}>{l}</text>
          </g>
        ))}
        {hours.map((h, i) => (
          <text key={h} x={X0 + (i / (hours.length - 1)) * (X1 - X0)} y={YB + 44} textAnchor="middle" fill={h === "3" || h === "4" ? P.amber : ink} fillOpacity={h === "3" || h === "4" ? 1 : 0.6} style={{ fontFamily: FONT, fontWeight: 700, fontSize: h === "3" ? 30 : 22 }}>{h}</text>
        ))}
        {area ? <path d={`${d} L${last[0]},${YB + 10} L${X0},${YB + 10} Z`} fill={paper ? "#111111" : P.teal} fillOpacity={paper ? 0.1 : 0.16} /> : null}
        <path d={d} fill="none" stroke={paper ? "#111111" : P.teal} strokeWidth={paper ? 6 : 5} strokeLinejoin="round" strokeLinecap="round" />
        <circle cx={last[0]} cy={last[1]} r={11} fill={P.amber} />
        <circle cx={last[0]} cy={last[1]} r={20 + 6 * Math.sin(f / 5)} fill="none" stroke={P.amber} strokeOpacity={0.4} strokeWidth={3} />
        {tops.map((u, k) => {
          const x = X0 + u * (X1 - X0);
          const on = lit(k) && reveal >= u;
          const s = on ? interpolate(t - hits[k], [0, 0.25], [0.4, 1], clamp) : 0;
          return on ? (
            <g key={k} transform={`translate(${x},${YT - 40}) scale(${s})`}>
              <rect x={-58} y={-24} width={116} height={40} rx={vi % 3 === 0 ? 20 : 6} fill={P.amber} />
              <text x={0} y={5} textAnchor="middle" fill={P.ink} style={{ fontFamily: FONT, fontWeight: 800, fontSize: 22, letterSpacing: 2 }}>{split ? "JAAG" : "JAAGE"}</text>
              <line x1={0} x2={0} y1={16} y2={36} stroke={P.amber} strokeWidth={3} />
            </g>
          ) : null;
        })}
        {zones.map(([l, u]) => (
          <text key={l} x={X0 + u * (X1 - X0)} y={YB - 20} textAnchor="middle" fill={ink} fillOpacity={reveal > u ? 0.85 : 0} style={{ fontFamily: FONT, fontWeight: 800, fontSize: 24, letterSpacing: 3 }}>{l}</text>
        ))}
      </svg>
      <div style={{ position: "absolute", left: 50, top: 46, display: "flex", alignItems: "center", gap: 14 }}>
        <div style={{ width: 14, height: 14, borderRadius: 7, background: P.amber, boxShadow: `0 0 16px ${P.amber}` }} />
        <div style={{ ...cond, fontSize: 40, color: ink, letterSpacing: 2 }}>{ev.title}</div>
        {ev.sub ? <div style={{ border: `2px solid ${P.teal}`, color: paper ? "#1b1420" : P.teal, ...cond, fontSize: 20, padding: "2px 12px", borderRadius: 16 }}>{ev.sub}</div> : null}
      </div>
      <div style={{ position: "absolute", left: 14, bottom: 10, fontFamily: FONT, fontSize: 14, color: paper ? "rgba(0,0,0,0.5)" : "rgba(255,255,255,0.5)" }}>Khaka: samjhane ke liye</div>
    </AbsoluteFill>
  );
};

// ---------- v1226 NAYA: Swarm — AI agents ka jhund servers par hamla. value = agents (700), vals = [ginti1, ginti2...] lines = labels, cellsAt par har ginti jalti. 8 variant VSEED se (grid/ring × dots/dash × dark/paper) ----------
const Swarm: React.FC<{ ev: Ev }> = ({ ev }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const t = ev.at + f / V1226_FPS;
  const vi = (VSEED + 5) % 8;
  const ring = vi % 2 === 0;
  const dash = vi % 4 >= 2;
  const paper = vi >= 4;
  const hits = ev.cellsAt ?? [];
  const out = interpolate(f, [0, 8, durationInFrames - 8, durationInFrames], [0, 1, 1, 0], clamp);
  const ink = paper ? "#111111" : CREAM;
  const SN = ev.n1 ?? 41;
  const srv = Array.from({ length: SN }).map((_, i) => {
    if (ring) { const a = (i / SN) * Math.PI * 2; return [860 + Math.cos(a) * 190, 380 + Math.sin(a) * 190] as [number, number]; }
    return [700 + (i % 7) * 74, 180 + Math.floor(i / 7) * 66] as [number, number];
  });
  const prog = interpolate(f, [6, Math.max(12, durationInFrames - 14)], [0, 1], clamp);
  const hacked = Math.floor(prog * SN);
  const AN = 140;
  const rnd = (i: number, k: number) => { const x = Math.sin(i * 127.1 + k * 311.7 + VSEED) * 43758.5453; return x - Math.floor(x); };
  const agents = Array.from({ length: AN }).map((_, i) => {
    const sx = 80 + rnd(i, 1) * 360, sy = 140 + rnd(i, 2) * 480;
    const tg = srv[Math.floor(rnd(i, 3) * SN)];
    const ph = ((f / V1226_FPS) * (0.35 + rnd(i, 4) * 0.5) + rnd(i, 5)) % 1;
    const e = ph * ph * (3 - 2 * ph);
    return [sx + (tg[0] - sx) * e, sy + (tg[1] - sy) * e, ph] as [number, number, number];
  });
  const vals = ev.vals ?? [];
  const labels = ev.lines ?? [];
  return (
    <AbsoluteFill style={{ opacity: out, background: paper ? CREAM : `radial-gradient(ellipse at 70% 50%, rgba(${TR},0.16), #05080c 72%)` }}>
      <AbsoluteFill style={{ backgroundImage: `radial-gradient(${paper ? "rgba(0,0,0,0.12)" : "rgba(255,255,255,0.07)"} 1px, transparent 1px)`, backgroundSize: "22px 22px" }} />
      <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
        {agents.map(([x, y, ph], i) => dash
          ? <line key={i} x1={x} y1={y} x2={x - 14} y2={y} stroke={P.teal} strokeOpacity={0.35 + 0.5 * ph} strokeWidth={3} strokeLinecap="round" />
          : <circle key={i} cx={x} cy={y} r={3.2} fill={P.teal} fillOpacity={0.35 + 0.6 * ph} />)}
        {srv.map(([x, y], i) => {
          const on = i < hacked;
          return (
            <g key={i}>
              <rect x={x - 24} y={y - 18} width={48} height={36} rx={ring ? 18 : 5} fill={on ? P.red : (paper ? "#e8ded0" : "#141c26")} stroke={on ? P.red : ink} strokeOpacity={on ? 1 : 0.35} strokeWidth={2} />
              <line x1={x - 14} x2={x + 14} y1={y - 5} y2={y - 5} stroke={on ? "#fff" : ink} strokeOpacity={on ? 0.9 : 0.3} strokeWidth={2} />
              <line x1={x - 14} x2={x + 6} y1={y + 5} y2={y + 5} stroke={on ? "#fff" : ink} strokeOpacity={on ? 0.9 : 0.3} strokeWidth={2} />
            </g>
          );
        })}
      </svg>
      <div style={{ position: "absolute", left: 50, top: 44, display: "flex", alignItems: "center", gap: 14 }}>
        <div style={{ width: 14, height: 14, borderRadius: 3, background: P.red, boxShadow: `0 0 16px ${P.red}` }} />
        <div style={{ ...cond, fontSize: 42, color: ink, letterSpacing: 2 }}>{ev.title}</div>
        {ev.sub ? <div style={{ border: `2px solid ${P.amber}`, color: paper ? "#111" : P.amber, ...cond, fontSize: 20, padding: "2px 12px", borderRadius: 16 }}>{ev.sub}</div> : null}
      </div>
      <div style={{ position: "absolute", left: 50, bottom: 70, display: "flex", gap: 18 }}>
        {vals.map((v, k) => {
          const on = hits[k] !== undefined && t >= hits[k];
          const s = on ? interpolate(t - hits[k], [0, 0.3], [0.6, 1], clamp) : 0;
          const n = Number(v);
          const shown = on ? Math.round(n * interpolate(t - hits[k], [0, 0.9], [0, 1], clamp)) : 0;
          return (
            <div key={k} style={{ opacity: on ? 1 : 0, transform: `scale(${s})`, transformOrigin: "left bottom", background: paper ? "#111" : "rgba(0,0,0,0.55)", border: `3px solid ${k === vals.length - 1 ? P.red : P.amber}`, borderRadius: vi % 3 === 0 ? 30 : 8, padding: "10px 20px" }}>
              <div style={{ ...cond, fontSize: 54, color: k === vals.length - 1 ? P.red : P.amber, lineHeight: 1 }}>{shown}</div>
              <div style={{ ...cond, fontSize: 20, color: "#fff", letterSpacing: 2 }}>{labels[k]}</div>
            </div>
          );
        })}
      </div>
      <div style={{ position: "absolute", right: 60, top: 50, ...cond, fontSize: 22, color: P.red, letterSpacing: 3, opacity: 0.6 + 0.4 * Math.sin(f / 4) }}>● {hacked}/{SN} {ev.hi ?? "SERVERS"}</div>
      <div style={{ position: "absolute", left: 14, bottom: 10, fontFamily: FONT, fontSize: 14, color: paper ? "rgba(0,0,0,0.5)" : "rgba(255,255,255,0.5)" }}>Khaka: samjhane ke liye</div>
    </AbsoluteFill>
  );
};

// ---------- v1226 NAYA: TermLog — agents ka khufiya message board (terminal). lines = "NAAM: paigham", har line cellsAt par type hoti. 8 variant VSEED se (green/amber/paper × left/center × cursor) ----------
const TermLog: React.FC<{ ev: Ev }> = ({ ev }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const t = ev.at + f / V1226_FPS;
  const vi = (VSEED + 3) % 8;
  const paper = vi % 3 === 2;
  const centered = vi % 2 === 1;
  const ink = paper ? "#111" : (vi % 4 < 2 ? "#7CFFB2" : P.amber);
  const out = interpolate(f, [0, 8, durationInFrames - 8, durationInFrames], [0, 1, 1, 0], clamp);
  const hits = ev.cellsAt ?? [];
  const lines = ev.lines ?? [];
  const cnt = ev.value ?? 0;
  const counter = Math.round(cnt * interpolate(f, [0, durationInFrames], [0.15, 1], clamp));
  return (
    <AbsoluteFill style={{ opacity: out, background: paper ? CREAM : "#030605", alignItems: "center", justifyContent: "center" }}>
      <AbsoluteFill style={{ backgroundImage: paper ? "none" : "repeating-linear-gradient(0deg, rgba(255,255,255,0.03) 0 2px, transparent 2px 4px)" }} />
      <div style={{ width: centered ? 900 : 1040, marginLeft: centered ? 0 : -60, border: `2px solid ${paper ? "#111" : ink}`, borderRadius: 14, background: paper ? "#fff" : "rgba(10,20,14,0.9)", boxShadow: paper ? "0 20px 50px rgba(0,0,0,0.25)" : `0 0 40px rgba(124,255,178,0.12)` }}>
        <div style={{ display: "flex", alignItems: "center", gap: 10, padding: "12px 18px", borderBottom: `1px solid ${paper ? "#ccc" : "rgba(255,255,255,0.12)"}` }}>
          {[P.red, P.amber, P.teal].map((c) => <div key={c} style={{ width: 14, height: 14, borderRadius: 7, background: c }} />)}
          <div style={{ ...cond, fontSize: 22, color: paper ? "#111" : "#fff", marginLeft: 12, letterSpacing: 2 }}>{ev.title}</div>
          <div style={{ marginLeft: "auto", ...cond, fontSize: 20, color: P.red }}>{ev.sub} {cnt ? counter.toLocaleString("en-US") : ""}</div>
        </div>
        <div style={{ padding: "18px 24px", minHeight: 300, fontFamily: "Consolas, 'Courier New', monospace", fontSize: 30, lineHeight: 1.5 }}>
          {lines.map((l, k) => {
            const st = hits[k] ?? ev.at + k * 0.8;
            if (t < st) return null;
            const n = Math.floor(interpolate(t - st, [0, 0.7], [0, l.length], clamp));
            const who = l.split(":")[0];
            const txt = l.slice(0, n);
            const wl = who.length + 1;
            return (
              <div key={k}>
                <span style={{ color: P.red, fontWeight: 700 }}>{txt.slice(0, Math.min(wl, n))}</span>
                <span style={{ color: ink }}>{txt.slice(wl)}</span>
                {n < l.length || (k === lines.length - 1 && Math.floor(f / 8) % 2 === 0) ? <span style={{ background: ink, color: ink }}>_</span> : null}
              </div>
            );
          })}
        </div>
      </div>
      <div style={{ position: "absolute", left: 14, bottom: 10, fontFamily: FONT, fontSize: 14, color: paper ? "rgba(0,0,0,0.5)" : "rgba(255,255,255,0.5)" }}>Khaka: samjhane ke liye</div>
    </AbsoluteFill>
  );
};

// ---------- v1226 NAYA: Jolt (neend ka jhatka) — sirf "jhatka" lafz par 0.5s ka ek jhatka + rang split (wajah wala hilna) ----------
const JOLTS = EVENTS.filter((e) => e.kind === "jolt").map((e) => S(e.at));
const joltK = (f: number) => {
  const j = JOLTS.find((a) => f >= a && f < a + 15);
  if (j === undefined) return 0;
  const d = f - j;
  return Math.exp(-d / 4) * (d < 1 ? 0.6 : 1);
};
const joltWrap = (f: number): React.CSSProperties => {
  const k = joltK(f);
  if (!k) return {};
  const j = JOLTS.find((a) => f >= a && f < a + 15)!;
  const d = f - j;
  return { transform: `translateY(${Math.sin(d * 2.4) * 16 * k}px) scale(${1 + 0.05 * k})` };
};
const JoltFlash: React.FC = () => {
  const f = useCurrentFrame();
  const k = joltK(f);
  if (!k) return null;
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <AbsoluteFill style={{ background: `radial-gradient(ellipse at center, rgba(0,0,0,0) 35%, rgba(${TR},${0.45 * k}) 100%)` }} />
      <AbsoluteFill style={{ boxShadow: `inset 0 0 0 ${10 * k}px ${CREAM}`, opacity: 0.6 * k }} />
    </AbsoluteFill>
  );
};

// ---------- v1226 NAYA: TugWar (rassa-kashi) — JAAG team vs NEEND team; rassi ka nishan cells par khiskta hai. 8 variant VSEED se ----------
const TugWar: React.FC<{ ev: Ev }> = ({ ev }) => {
  const f = useCurrentFrame();
  const t = ev.at + f / V1226_FPS;
  const vi = VSEED % 8;
  const round = vi % 2 === 0;
  const braided = vi % 4 >= 2;
  const tilt = vi >= 4 ? -4 : 0;
  const at = ev.cellsAt ?? [];
  const pos = (ev.vals ?? []).map(Number); // har cell par rassi ki jagah -1 (jaag) .. +1 (neend)
  let p = 0;
  for (let i = 0; i < at.length; i++) {
    const k = interpolate(t - at[i], [0, 0.7], [0, 1], { ...clamp, easing: Easing.out(Easing.back(1.6)) });
    const prev = i === 0 ? 0 : pos[i - 1];
    if (t >= at[i]) p = prev + (pos[i] - prev) * k;
  }
  const inn = spring({ frame: f, fps: V1226_FPS, config: { damping: 15 } });
  const out = interpolate(f, [ev.dur * V1226_FPS - 8, ev.dur * V1226_FPS], [1, 0], clamp);
  const cx = W / 2 + p * 230;
  const wob = Math.sin(f * 0.5) * 3;
  const names = ev.lines ?? ["JAAG TEAM", "NEEND TEAM"];
  const team = (side: number) => {
    const col = side < 0 ? P.amber : P.teal;
    const win = side < 0 ? p < -0.15 : p > 0.15;
    const x = side < 0 ? 70 : W - 70 - 260;
    return (
      <div style={{ position: "absolute", left: x + (side < 0 ? -1 : 1) * (1 - inn) * 300, top: 250, width: 260, textAlign: "center", transform: `scale(${win ? 1.08 : 0.94})` }}>
        <div style={{ width: 190, height: 190, margin: "0 auto", borderRadius: round ? 95 : 26, background: col, display: "flex", alignItems: "center", justifyContent: "center", boxShadow: `${side < 0 ? -10 : 10}px 10px 0 ${CREAM}` }}>
          <Icon name={side < 0 ? "eye" : "brain"} color={P.ink} size={120} />
        </div>
        <div style={{ ...cond, fontSize: 34, color: CREAM, marginTop: 22, textTransform: "uppercase" }}>{names[side < 0 ? 0 : 1]}</div>
        <div style={{ ...cond, fontSize: 18, color: col, letterSpacing: 3 }}>{side < 0 ? "JAGAATI HAI" : "SULAATI HAI"}</div>
      </div>
    );
  };
  return (
    <AbsoluteFill style={{ opacity: out }}>
      <BlurBackdrop offset={0} />
      <AbsoluteFill style={{ transform: `rotate(${tilt}deg)` }}>
        <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
          <line x1={300} y1={345 + wob} x2={W - 300} y2={345 - wob} stroke={CREAM} strokeWidth={braided ? 12 : 9} strokeDasharray={braided ? "18 8" : undefined} strokeLinecap="round" opacity={inn} />
          <line x1={W / 2} y1={300} x2={W / 2} y2={390} stroke="rgba(245,235,221,0.35)" strokeWidth={3} strokeDasharray="6 6" />
        </svg>
        <div style={{ position: "absolute", left: cx - 22, top: 320, width: 44, height: 50, background: P.red, clipPath: "polygon(0 0, 100% 0, 100% 70%, 50% 100%, 0 70%)", boxShadow: "0 0 20px rgba(0,0,0,0.5)" }} />
        {team(-1)}
        {team(1)}
      </AbsoluteFill>
      <div style={{ position: "absolute", left: 0, right: 0, top: 60, textAlign: "center", ...cond, fontSize: 46, color: CREAM, letterSpacing: 4, textTransform: "uppercase" }}>{ev.title}</div>
      {ev.sub ? <div style={{ position: "absolute", left: 0, right: 0, top: 118, textAlign: "center" }}><span style={{ background: P.amber, color: P.ink, ...cond, fontSize: 22, padding: "3px 14px", borderRadius: 20 }}>{ev.sub}</span></div> : null}
    </AbsoluteFill>
  );
};

const BG_KINDS = new Set(["swarm", "term", "cycle", "trace", "tug", "gauge", "route", "paper", "pct", "dots", "eog", "sizewar", "eggscale", "bars", "brain", "full", "stageC", "chapter", "freeze", "side", "end", "cnslam", "cnsplit", "cd", "blueprint", "satiate", "agecurve", "loop", "fork", "depth"]);
export const V1226: React.FC = () => {
  const f = useCurrentFrame();
  const nowEv = EVENTS.filter((e) => f >= S(e.at) && f < S(e.at + e.dur)); // Sequence wali hi rounding
  const fullBg = nowEv.some((e) => BG_KINDS.has(e.kind));
  const sfx = plan.sfx as [number, string, number][];
  return (
    <AbsoluteFill style={{ background: P.char }}>
      <AbsoluteFill style={joinWrap(f)}>
      <AbsoluteFill style={joltWrap(f)}>
      {/* base speaker FULL jab koi bg event na ho */}
      {!fullBg ? <Speaker /> : null}

      {EVENTS.map((ev, i) => {
        const from = S(ev.at);
        const d = Math.max(1, S(ev.at + ev.dur) - from);
        let el: React.ReactNode = null;
        if (ev.kind === "side") el = <SideWindow ev={ev} />;
        else if (ev.kind === "stageC") el = <StageC ev={ev} />;
        else if (ev.kind === "full") el = <BigCutaway ev={ev} />;
        else if (ev.kind === "chapter") el = <ChapterCard ev={ev} />;
        else if (ev.kind === "end") el = <BlurBackdrop offset={from} />;
        else if (ev.kind === "cnslam") el = <CNSlam ev={ev} />;
        else if (ev.kind === "cnsplit") el = <CNSplit ev={ev} />;
        else if (ev.kind === "cd") el = <CDGrid ev={ev} words={WORDS} />;
        else if (ev.kind === "blueprint") el = <Blueprint ev={ev} />;
        else if (ev.kind === "satiate") el = <Satiate ev={ev} />;
        else if (ev.kind === "agecurve") el = <AgeCurve ev={ev} />;
        else if (ev.kind === "loop") el = <LoopFx ev={ev} />;
        else if (ev.kind === "route") el = <RouteMap ev={ev} />;
        else if (ev.kind === "tug") el = <TugWar ev={ev} />;
        else if (ev.kind === "trace") el = <SleepTrace ev={ev} />;
        else if (ev.kind === "cycle") el = <CycleWave ev={ev} />;
        else if (ev.kind === "swarm") el = <Swarm ev={ev} />;
        else if (ev.kind === "term") el = <TermLog ev={ev} />;
        else if (ev.kind === "gauge") el = <PressureGauge ev={ev} />;
        else if (ev.kind === "fork") el = <ForkFx ev={ev} />;
        else if (ev.kind === "depth") el = <DepthFx ev={ev} />;
        else if (ev.kind === "brain") el = <BrainScan ev={ev} />;
        else if (ev.kind === "sizewar") el = <SizeWar ev={ev} />;
        else if (ev.kind === "eggscale") el = <EggScale ev={ev} />;
        else if (ev.kind === "bars") el = <GeneBars ev={ev} />;
        else if (ev.kind === "paper") el = <PaperCard ev={ev} />;
        else if (ev.kind === "pct") el = <PctChart ev={ev} />;
        else if (ev.kind === "dots") el = <DotPeople ev={ev} />;
        else if (ev.kind === "eog") el = <EyeSignal ev={ev} />;
        if (!el) return null;
        return (
          <Sequence key={"bg" + i} from={from} durationInFrames={d}>
            {el}
          </Sequence>
        );
      })}

      {/* speaker box on top of bg events (side / bubble / end) */}
      {fullBg ? <Speaker /> : null}

      {/* overlays */}
      {EVENTS.map((ev, i) => {
        const from = S(ev.at);
        const d = Math.max(1, S(ev.at + ev.dur) - from);
        let el: React.ReactNode = null;
        if (ev.kind === "echo") el = <EchoFx ev={ev} />;
        else if (ev.kind === "meter") el = <MemoryMeter ev={ev} />;
        else if (ev.kind === "fact") el = <FactChip ev={ev} />;
        else if (ev.kind === "float") el = <FloatCard ev={ev} />;
        else if (ev.kind === "counter") el = <CounterBadge ev={ev} />;
        else if (ev.kind === "glossary") el = <GlossaryPop ev={ev} />;
        else if (ev.kind === "quote") el = <PinnedQuote ev={ev} words={WORDS} />;
        else if (ev.kind === "date") el = <DateTag text={ev.text ?? ""} />;
        else if (ev.kind === "location") el = <LocationTag text={ev.text ?? ""} />;
        else if (ev.kind === "minimap") el = <MiniMap ev={ev} />;
        else if (ev.kind === "source") el = <SourceChip text={ev.text ?? ""} />;
        else if (ev.kind === "ledger") el = <CNLedger ev={ev} />;
        else if (ev.kind === "face") el = <FaceCard ev={ev} />;
        else if (ev.kind === "sub") el = (
          <AbsoluteFill style={{ transform: "translate(-50px, -170px) scale(2)", transformOrigin: "140px 664px" }}>
            <Subscribe />
          </AbsoluteFill>
        );
        else if (ev.kind === "end") el = <EndScreen recap={ev.lines ?? []} next={[ev.title ?? "", ev.sub ?? ""]} />;
        if (!el) return null;
        return (
          <Sequence key={"ov" + i} from={from} durationInFrames={d}>
            {el}
          </Sequence>
        );
      })}

      {EVENTS.filter((ev) => ev.img && ev.kind !== "glossary").map((ev, i) => (
        <Sequence key={"cr" + i} from={S(ev.at)} durationInFrames={Math.max(1, S(ev.at + ev.dur) - S(ev.at))}>
          <CreditTag img={ev.img!} />
        </Sequence>
      ))}
      </AbsoluteFill>
      </AbsoluteFill>
      <JoltFlash />
      <JoinOverlay />
      <ProgressBar />
      <Captions />

      {(plan.flashes as number[]).map((a, i) => (
        <WhiteFlash key={"wf" + i} at={a} />
      ))}
      {(plan.leaks as number[]).map((a, i) => (
        <LightLeak key={"ll" + i} at={a} />
      ))}
      {(plan.dips as [number, number][]).map(([a, b], i) => (
        <BlackDip key={"bd" + i} from={a} to={b} />
      ))}

      <Grade />

      {/* audio */}
      {getInputProps().noVoice ? null : <Audio src={staticFile(VID)} />}
      {MUSIC.map((m, i) => (
        <Sequence key={"m" + i} from={S(m.at)} durationInFrames={S(m.dur)}>
          <Audio src={staticFile(`music/mixkit/${m.file}`)} loop volume={(fr) => musicVolAt(m.at + fr / V1226_FPS, m)} />
        </Sequence>
      ))}
      {sfx.map(([at, file, vol], i) => (
        <Sequence key={"s" + i} from={Math.max(0, S(at))} durationInFrames={S(3)}>
          <Audio src={staticFile(`sfx-library/${file}`)} volume={vol} />
        </Sequence>
      ))}
    </AbsoluteFill>
  );
};
