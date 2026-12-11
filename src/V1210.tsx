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
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";

// v1210 — OUR_STYLE.md (v3 "Side-Frame Doc") demo. Har element kam az kam ek baar.
// Layouts: A Slide-Aside, B Floating Card, C Cutout over b-roll, D Full cutaway + Corner Bubble.

export const V1210_FPS = 30;
export const V1210_DUR = Math.round(27.6 * V1210_FPS);
const W = 1280;
const H = 720;
const VID = "a-roll/v1210/combined.mp4";
const S = (s: number) => Math.round(s * V1210_FPS);
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const ease = (x: number) => {
  const t = Math.min(1, Math.max(0, x));
  return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
};
const easeOut = (x: number) => 1 - Math.pow(1 - Math.min(1, Math.max(0, x)), 3);

// ---------- palette (OUR_STYLE sec 7) ----------
const P = {
  char: "#101318",
  navy: "rgba(14,26,43,0.85)",
  navySolid: "#0E1A2B",
  amber: "#FFB020",
  teal: "#19C3B3",
  red: "#E0262F",
  white: "#F4F4F2",
};
const FONT = "Bahnschrift, 'Arial Narrow', Arial, sans-serif";
const cond: React.CSSProperties = { fontFamily: FONT, fontStretch: "condensed", fontWeight: 700, letterSpacing: 0.5 };

// ---------- timeline (seconds) ----------
const T = {
  freeze: 2.25,
  cutD: 3.65,
  whip: 5.6,
  layA: 8.4,
  layB: 10.95,
  layC: 12.9,
  back: 16.05,
  split: 16.7,
  speak: 19.25,
  dip: 20.5,
  quote: 20.77,
  punch: 22.6,
  fact: 22.9,
  end: 24.13,
  total: 27.6,
};
const CHAPTERS = [
  { at: 0, name: "01 · MANDI" },
  { at: T.layB, name: "02 · BILAL" },
  { at: T.split, name: "03 · SOORAJ" },
];

// ---------- words (Roman Urdu, ASR timestamps) ----------
const ROMAN = (
  "Dopahar ke 12 baj-kar char minute Karachi ki sabzi mandi garmi itni hai ke paseena kaan ke peeche se beh-kar qameez tak aa-raha hai " +
  "Akram bhai rehri par tamatar tol rahe hain unka 8-saal ka beta Bilal baar-baar khamoshi se sooraj ki taraf dekhta hai " +
  "aur Akram bhai har baar uska sar neeche kar dete-hain halki awaaz mein kehte-hain sooraj ko mat dekh aankhein kharab ho-jayengi"
).split(" ");
const AMBER_W = new Set(["12", "char", "minute", "karachi", "akram", "8-saal", "bilal", "sooraj", "rehri"]);
const RED_W = new Set(["kharab", "aankhein", "garmi"]);

type Word = { text: string; s: number; e: number };
type Caption = { text: string; startMs: number; endMs: number };

// ---------- shared bits ----------
const Plate: React.FC<{ label: string; tint: string; seed: string; push?: number }> = ({ label, tint, seed, push = 0.06 }) => {
  // B-roll SLOT — jab real footage aa jaye to yahan <OffthreadVideo>/<Img> lagega. Ken Burns already chal raha hai.
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const k = f / Math.max(1, durationInFrames);
  const dx = (random(seed) - 0.5) * 40;
  return (
    <AbsoluteFill style={{ overflow: "hidden", background: P.char }}>
      <AbsoluteFill
        style={{
          transform: `scale(${1.05 + push * k}) translateX(${dx * k}px)`,
          background: `radial-gradient(ellipse at ${30 + random(seed + "x") * 40}% ${30 + random(seed + "y") * 30}%, ${tint} 0%, rgba(0,0,0,0) 60%), linear-gradient(135deg, #1a1f27 0%, #0c0f14 100%)`,
        }}
      />
      <AbsoluteFill
        style={{
          backgroundImage: "repeating-linear-gradient(115deg, rgba(255,255,255,0.025) 0 2px, transparent 2px 22px)",
        }}
      />
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", textAlign: "center" }}>
        <div style={{ ...cond, fontSize: 18, color: P.teal, letterSpacing: 4, marginBottom: 8 }}>B-ROLL SLOT</div>
        <div style={{ ...cond, fontSize: 44, color: "rgba(244,244,242,0.55)", maxWidth: 760, lineHeight: 1.1 }}>{label}</div>
      </AbsoluteFill>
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
      <AbsoluteFill style={{ background: `radial-gradient(circle at ${cx}px ${cy}px, rgba(255,255,255,1) 0px, rgba(255,250,225,1) ${38 * pulse}px, rgba(255,214,140,0.85) ${90 * pulse}px, rgba(255,180,80,0.35) ${260 * pulse}px, rgba(255,160,60,0) ${560}px)` }} />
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
          <circle key={i} cx={cx + (fx - cx) * t} cy={cy + (fy - cy) * t} r={[22, 50, 14, 80][i]} fill={["rgba(25,195,179,0.18)", "rgba(255,176,32,0.12)", "rgba(255,255,255,0.3)", "rgba(25,195,179,0.08)"][i]} />
        ))}
      </svg>
      <AbsoluteFill style={{ background: "linear-gradient(0deg, rgba(60,40,20,0.35) 0%, rgba(0,0,0,0) 35%)" }} />
    </AbsoluteFill>
  );
};

// Horizontal-only blur for whip-pans
const HBlurDefs: React.FC<{ amount: number }> = ({ amount }) => (
  <svg width={0} height={0} style={{ position: "absolute" }}>
    <filter id="hblur" x="-20%" y="0" width="140%" height="100%">
      <feGaussianBlur stdDeviation={`${amount} 0`} />
    </filter>
  </svg>
);

// ---------- speaker layer with morphing box (the Side-Frame engine) ----------
type Box = { x: number; y: number; w: number; h: number; r: number; s: number; fx: number; fy: number; o: number; ring: number };
const FULL: Box = { x: 0, y: 0, w: W, h: H, r: 0, s: 1, fx: 640, fy: 360, o: 1, ring: 0 };
const LEFT: Box = { x: 40, y: 70, w: 500, h: 580, r: 24, s: 0.92, fx: 655, fy: 330, o: 1, ring: 0 };
const BUBBLE: Box = { x: 1010, y: 440, w: 230, h: 230, r: 115, s: 0.6, fx: 645, fy: 250, o: 1, ring: 1 };
const HIDE: Box = { ...FULL, o: 0 };
const KEYS: { at: number; box: Box; morph: number }[] = [
  { at: 0, box: FULL, morph: 0 },
  { at: T.freeze, box: HIDE, morph: 0 },
  { at: T.cutD + 0.25, box: BUBBLE, morph: 0 },
  { at: T.layA, box: LEFT, morph: 0.45 },
  { at: T.layB, box: FULL, morph: 0.4 },
  { at: T.layC, box: HIDE, morph: 0 },
  { at: T.back, box: FULL, morph: 0 },
  { at: T.split, box: HIDE, morph: 0 },
  { at: T.speak, box: FULL, morph: 0 },
  { at: T.end, box: LEFT, morph: 0.5 },
];
const lerpBox = (a: Box, b: Box, k: number): Box => {
  const o = {} as Box;
  (Object.keys(a) as (keyof Box)[]).forEach((key) => (o[key] = a[key] + (b[key] - a[key]) * k));
  return o;
};
const boxAt = (t: number): Box => {
  let i = 0;
  while (i + 1 < KEYS.length && KEYS[i + 1].at <= t) i++;
  const cur = KEYS[i];
  if (i === 0 || cur.morph === 0) return cur.box;
  return lerpBox(KEYS[i - 1].box, cur.box, ease((t - cur.at) / cur.morph));
};

const SpeakerVideo: React.FC<{ offset?: number }> = ({ offset = 0 }) => <OffthreadVideo src={staticFile(VID)} muted trimBefore={offset || undefined} style={{ width: W, height: H }} />;

const Speaker: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / V1210_FPS;
  const b = boxAt(t);
  if (b.o < 0.01) return null;
  // slow push-in during FULL holds + zoom punch on "kharab"
  const fullness = b.w / W;
  const push = fullness > 0.99 ? 1 + interpolate(t, [0, T.freeze], [0, 0.03], clamp) * (t < T.freeze ? 1 : 0) + interpolate(t, [T.speak, T.end], [0, 0.04], clamp) : 1;
  const punchK = interpolate(t, [T.punch, T.punch + 0.1, T.punch + 0.6], [0, 1, 0.5], clamp);
  const punch = 1 + punchK * 0.08 * (fullness > 0.99 ? 1 : 0);
  const bubblePop = b.ring > 0.5 ? spring({ frame: f - S(T.cutD + 0.25), fps: V1210_FPS, config: { damping: 11, stiffness: 160 } }) : 1;
  const s = b.s * push * punch;
  const freezeEnd = t >= T.end;
  const audioLevel = 0.5 + 0.5 * Math.abs(Math.sin(f / 3.1) * Math.sin(f / 7.3));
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
        transform: `scale(${bubblePop})`,
        boxShadow: b.r > 1 ? `0 18px 50px rgba(0,0,0,0.55)${b.ring > 0.5 ? `, 0 0 0 ${4 + audioLevel * 3}px ${P.amber}` : ""}` : undefined,
      }}
    >
      <div style={{ position: "absolute", left: b.w / 2 - b.fx * s, top: b.h / 2 - b.fy * s, width: W * s, height: H * s }}>
        <div style={{ width: W, height: H, transform: `scale(${s})`, transformOrigin: "0 0" }}>
          {freezeEnd ? (
            <Freeze frame={S(T.end) - 2}>
              <SpeakerVideo />
            </Freeze>
          ) : (
            <SpeakerVideo />
          )}
        </div>
      </div>
    </div>
  );
};

// Blurred speaker backdrop behind Side-Frame layouts
const BlurBackdrop: React.FC<{ freezeAt?: number; offset?: number }> = ({ freezeAt, offset }) => (
  <AbsoluteFill style={{ filter: "blur(28px) brightness(0.35) saturate(0.7)", transform: "scale(1.15)" }}>
    {freezeAt !== undefined ? (
      <Freeze frame={freezeAt}>
        <SpeakerVideo />
      </Freeze>
    ) : (
      <SpeakerVideo offset={offset} />
    )}
  </AbsoluteFill>
);

// ---------- overlays ----------
const TypeText: React.FC<{ text: string; start: number; cps?: number }> = ({ text, start, cps = 22 }) => {
  const f = useCurrentFrame();
  const n = Math.max(0, Math.floor(((f - start) / V1210_FPS) * cps));
  return <>{text.slice(0, n)}</>;
};

const DateTag: React.FC = () => {
  const f = useCurrentFrame();
  const out = interpolate(f, [S(T.freeze) - 6, S(T.freeze)], [1, 0], clamp);
  const inn = interpolate(f, [3, 9], [0, 1], clamp);
  return (
    <div style={{ position: "absolute", left: 40, top: 44, display: "flex", opacity: inn * out, transform: `translateX(${(1 - inn) * -30}px)` }}>
      <div style={{ width: 8, background: P.amber }} />
      <div style={{ background: "#000", color: P.white, ...cond, fontSize: 34, padding: "6px 16px 4px" }}>
        <TypeText text="DOPAHAR · 12:04 PM" start={4} />
      </div>
    </div>
  );
};

const ProgressBar: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / V1210_FPS;
  const p = Math.min(1, t / T.end);
  const vis = interpolate(t, [T.end, T.end + 0.4], [1, 0], clamp);
  const active = CHAPTERS.filter((c) => c.at <= t).pop()!;
  const since = t - active.at;
  const labelO = interpolate(since, [0, 0.2, 1.5, 1.8], [0, 1, 1, 0], clamp);
  const blink = since < 0.6 ? (Math.floor(since * 10) % 2 ? 1 : 0.3) : 1;
  return (
    <AbsoluteFill style={{ opacity: vis }}>
      <div style={{ position: "absolute", left: 0, top: 0, width: W, height: 5, background: "rgba(255,255,255,0.12)" }} />
      <div style={{ position: "absolute", left: 0, top: 0, width: W * p, height: 5, background: P.teal, boxShadow: `0 0 10px ${P.teal}` }} />
      {CHAPTERS.map((c, i) => (
        <div key={i} style={{ position: "absolute", left: (c.at / T.end) * W - 2, top: 0, width: 5, height: 9, background: c === active ? P.amber : "#fff", opacity: c === active ? blink : 0.7 }} />
      ))}
      <div style={{ position: "absolute", left: 40, top: 12, ...cond, fontSize: 18, color: P.amber, letterSpacing: 3, opacity: labelO }}>{active.name}</div>
    </AbsoluteFill>
  );
};

let worldCache: { features: { properties: { name: string }; geometry: unknown }[] } | null = null;
const MiniMap: React.FC = () => {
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
  const sz = 176;
  const inn = spring({ frame: f, fps: V1210_FPS, config: { damping: 14 } });
  const out = interpolate(f, [durationInFrames - 8, durationInFrames], [1, 0], clamp);
  const z = interpolate(f, [0, 40], [1, 2.2], { ...clamp, easing: easeOut });
  const proj = geoMercator().scale(420 * z).center([67.0, 25.5]).translate([sz / 2, sz / 2]);
  const path = geoPath(proj);
  const k = proj([67.01, 24.86]) ?? [sz / 2, sz / 2];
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
      <div style={{ position: "absolute", left: "50%", bottom: -14, transform: "translateX(-50%)", background: "#000", color: P.white, ...cond, fontSize: 16, padding: "3px 10px", letterSpacing: 2 }}>KARACHI</div>
    </div>
  );
};

const LocationTag: React.FC<{ text: string }> = ({ text }) => {
  const f = useCurrentFrame();
  const w = interpolate(f, [2, 10], [0, 1], { ...clamp, easing: easeOut });
  return (
    <div style={{ position: "absolute", left: "50%", top: 612, transform: "translateX(-50%)", background: P.amber, color: "#000", ...cond, fontSize: 30, padding: "4px 18px 2px", clipPath: `inset(0 ${(1 - w) * 100}% 0 0)` }}>
      <TypeText text={text} start={6} cps={30} />
    </div>
  );
};

const SmallTag: React.FC<{ text: string; style: React.CSSProperties }> = ({ text, style }) => (
  <div style={{ position: "absolute", ...cond, fontSize: 14, letterSpacing: 2, color: "rgba(255,255,255,0.8)", background: "rgba(0,0,0,0.45)", padding: "3px 8px", ...style }}>{text}</div>
);

const SourceChip: React.FC<{ text: string }> = ({ text }) => {
  const f = useCurrentFrame();
  const o = interpolate(f, [0, 8, S(2.5) - 8, S(2.5)], [0, 1, 1, 0], clamp);
  return (
    <div style={{ position: "absolute", left: 34, top: 650, opacity: o, transform: `translateY(${(1 - Math.min(1, f / 8)) * 10}px)`, display: "flex", alignItems: "center", gap: 8, background: "rgba(14,26,43,0.7)", backdropFilter: "blur(6px)", border: "1px solid rgba(255,255,255,0.18)", borderRadius: 30, padding: "5px 14px", color: P.white, fontFamily: FONT, fontSize: 16 }}>
      <span style={{ color: P.teal }}>●</span>
      {text}
    </div>
  );
};

const PopIn: React.FC<{ delay?: number; children: React.ReactNode; style?: React.CSSProperties; rot?: number }> = ({ delay = 0, children, style, rot = 0 }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const s = spring({ frame: f - delay, fps: V1210_FPS, config: { damping: 10, stiffness: 170 } });
  const out = interpolate(f, [durationInFrames - 7, durationInFrames], [1, 0], clamp);
  const drift = Math.sin(f / 25) * 4;
  return (
    <div style={{ position: "absolute", ...style, opacity: Math.min(1, s * 1.4) * out, transform: `scale(${0.85 + 0.15 * s}) rotate(${rot}deg) translateY(${drift}px)` }}>{children}</div>
  );
};

const GlossaryPop: React.FC = () => (
  <PopIn delay={0} rot={-1.5} style={{ left: 600, top: 96 }}>
    <div style={{ background: P.navySolid, borderLeft: `6px solid ${P.teal}`, padding: "10px 18px", boxShadow: "0 10px 30px rgba(0,0,0,0.5)" }}>
      <div style={{ ...cond, fontSize: 30, color: P.amber }}>REHRI</div>
      <div style={{ fontFamily: FONT, fontSize: 19, color: P.white }}>thela — pahiyon wali haath-gaari</div>
    </div>
  </PopIn>
);

const CounterBadge: React.FC = () => {
  const f = useCurrentFrame();
  const n = Math.round(interpolate(f, [4, 26], [0, 8], { ...clamp, easing: easeOut }));
  return (
    <PopIn style={{ left: 120, top: 170 }}>
      <div style={{ textAlign: "center", background: "rgba(14,26,43,0.8)", padding: "14px 34px 12px", borderRadius: 14, border: `2px solid ${P.amber}` }}>
        <div style={{ fontFamily: "Consolas, monospace", fontWeight: 700, fontSize: 110, lineHeight: 1, color: P.amber }}>{n}</div>
        <div style={{ ...cond, fontSize: 26, color: P.white, letterSpacing: 4 }}>SAAL</div>
        <div style={{ fontFamily: FONT, fontSize: 15, color: "rgba(255,255,255,0.6)", marginTop: 2 }}>Bilal ki umar</div>
      </div>
    </PopIn>
  );
};

const FloatCard: React.FC = () => (
  <PopIn delay={3} rot={3} style={{ left: 870, top: 110 }}>
    <div style={{ width: 300, background: "#fff", padding: 10, paddingBottom: 14, boxShadow: "0 20px 50px rgba(0,0,0,0.6)" }}>
      <div style={{ width: 280, height: 250, position: "relative", overflow: "hidden" }}>
        <Plate label="Bilal (8 saal) — mandi mein" tint="rgba(25,195,179,0.55)" seed="bilal" />
      </div>
      <div style={{ ...cond, fontSize: 28, color: "#111", marginTop: 8 }}>BILAL</div>
      <div style={{ fontFamily: FONT, fontSize: 15, color: "#555" }}>Akram bhai ka beta</div>
    </div>
  </PopIn>
);

const FactChip: React.FC = () => {
  const f = useCurrentFrame();
  const x = interpolate(f, [0, 9], [-460, 0], { ...clamp, easing: easeOut });
  return (
    <div style={{ position: "absolute", left: 40 + x, top: 600, display: "flex", alignItems: "stretch", boxShadow: "0 10px 30px rgba(0,0,0,0.5)" }}>
      <div style={{ background: P.amber, color: "#000", ...cond, fontSize: 24, padding: "8px 14px", borderRadius: "10px 0 0 10px" }}>FACT</div>
      <div style={{ background: "#000", color: P.white, ...cond, fontSize: 24, padding: "8px 16px", borderRadius: "0 10px 10px 0" }}>
        SEEDHA SOORAJ DEKHNA = <span style={{ color: P.amber }}>RETINA DAMAGE</span>
      </div>
    </div>
  );
};

const PinnedQuote: React.FC<{ words: Word[] }> = ({ words }) => {
  const f = useCurrentFrame();
  const t = T.quote + f / V1210_FPS;
  const inn = spring({ frame: f, fps: V1210_FPS, config: { damping: 15 } });
  return (
    <div style={{ position: "absolute", left: 770, top: 140, width: 540, opacity: inn, transform: `translateX(${(1 - inn) * 60}px)` }}>
      <div style={{ background: "linear-gradient(135deg, #16263b 0%, #0b1522 100%)", border: "1px solid rgba(255,255,255,0.14)", borderRight: "none", borderRadius: "18px 0 0 18px", padding: "26px 70px 22px 30px", boxShadow: "0 20px 60px rgba(0,0,0,0.55)" }}>
        <div style={{ fontFamily: "Georgia, serif", fontSize: 90, lineHeight: 0.6, color: P.amber, height: 40 }}>“</div>
        <div style={{ fontFamily: "Georgia, serif", fontSize: 38, lineHeight: 1.25, color: P.white }}>
          {words.map((w, i) => (
            <span key={i} style={{ opacity: t >= w.s - 0.05 ? 1 : 0.12, color: RED_W.has(w.text.toLowerCase()) && t >= w.s ? "#ff5a5f" : undefined }}>
              {w.text.replace("-", " ")}{" "}
            </span>
          ))}
        </div>
        <div style={{ ...cond, fontSize: 18, color: P.teal, marginTop: 14, letterSpacing: 2 }}>— AKRAM BHAI</div>
      </div>
    </div>
  );
};

// Freeze-frame intro: frame rukta hai (background intact, koi cutout nahi), naam frame ke upar
const FreezeIntro: React.FC = () => {
  const f = useCurrentFrame();
  const txt = interpolate(f, [3, 14], [0, 1], { ...clamp, easing: easeOut });
  const dim = interpolate(f, [0, 6], [0, 1], clamp);
  const push = 1 + f * 0.0012;
  return (
    <AbsoluteFill style={{ transform: `scale(${push})` }}>
      <AbsoluteFill style={{ filter: `grayscale(${dim}) brightness(${1 - dim * 0.55})` }}>
        <Freeze frame={S(T.freeze) + 1}>
          <SpeakerVideo />
        </Freeze>
      </AbsoluteFill>
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
        <div style={{ ...cond, fontSize: 250, color: "transparent", WebkitTextStroke: `3px ${P.amber}`, letterSpacing: 18 * txt, opacity: txt, transform: `translateY(${-40 + (1 - txt) * 40}px)` }}>KARACHI</div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// Layout C — speaker window (background INTACT, no cutout) over full b-roll, amber rim light
const CutoutStage: React.FC = () => {
  const f = useCurrentFrame();
  const inn = interpolate(f, [0, 10], [0, 1], { ...clamp, easing: easeOut });
  const ww = 560;
  const wh = 620;
  const s = wh / H;
  return (
    <AbsoluteFill>
      <SunPlate />
      <div
        style={{
          position: "absolute",
          left: 60 + (1 - inn) * -120,
          top: (H - wh) / 2,
          width: ww,
          height: wh,
          borderRadius: 24,
          overflow: "hidden",
          opacity: inn,
          boxShadow: `0 0 0 3px ${P.amber}, 0 0 24px rgba(255,176,32,0.55), 0 18px 50px rgba(0,0,0,0.55)`,
        }}
      >
        <div style={{ position: "absolute", left: ww / 2 - (W * s) / 2, top: 0, width: W * s, height: H * s }}>
          <div style={{ width: W, height: H, transform: `scale(${s})`, transformOrigin: "0 0" }}>
            <SpeakerVideo offset={S(T.layC)} />
          </div>
        </div>
      </div>
    </AbsoluteFill>
  );
};

const CompareSplit: React.FC = () => {
  const f = useCurrentFrame();
  const wipe = interpolate(f, [0, 12], [0, 1], { ...clamp, easing: easeOut });
  const div = 640 + Math.sin(f / 18) * 10;
  return (
    <AbsoluteFill style={{ background: P.char }}>
      <div style={{ position: "absolute", left: 0, top: 0, width: div, height: H, overflow: "hidden", clipPath: `inset(0 ${(1 - wipe) * 100}% 0 0)` }}>
        <div style={{ position: "absolute", left: -320, top: 0, width: W, height: H }}>
          <SunPlate cx={760} cy={180} />
        </div>
        <PopIn delay={8} style={{ left: 40, top: 70 }}>
          <div style={{ background: "#000", color: P.white, ...cond, fontSize: 30, padding: "6px 16px" }}>
            BILAL <span style={{ color: P.amber }}>↑ SOORAJ KI TARAF</span>
          </div>
        </PopIn>
      </div>
      <div style={{ position: "absolute", left: div, top: 0, width: W - div, height: H, overflow: "hidden", clipPath: `inset(0 0 0 ${(1 - wipe) * 100}%)` }}>
        <Plate label="Akram bhai, bete ka sar neeche karte hue" tint="rgba(255,176,32,0.45)" seed="akram" />
        <PopIn delay={14} style={{ right: 40, top: 70 }}>
          <div style={{ background: "#000", color: P.white, ...cond, fontSize: 30, padding: "6px 16px" }}>
            AKRAM BHAI <span style={{ color: P.teal }}>↓ SAR NEECHE</span>
          </div>
        </PopIn>
      </div>
      <div style={{ position: "absolute", left: div - 3, top: (1 - wipe) * 360, width: 6, height: H * wipe, background: P.teal, boxShadow: `0 0 18px ${P.teal}` }} />
    </AbsoluteFill>
  );
};

const EndScreen: React.FC = () => {
  const f = useCurrentFrame();
  const recap = ["MANDI", "BILAL", "SOORAJ"];
  return (
    <AbsoluteFill>
      {recap.map((r, i) => (
        <Sequence key={r} from={i * 7} durationInFrames={S(1.2) - i * 7} layout="none">
          <PopIn rot={(i - 1) * 4} style={{ left: 640 + i * 190, top: 250 }}>
            <div style={{ width: 170, height: 110, background: "#fff", padding: 6 }}>
              <div style={{ width: 158, height: 98, position: "relative", overflow: "hidden" }}>
                {r === "SOORAJ" ? <SunPlate cx={110} cy={40} /> : <Plate label="" tint={i ? "rgba(25,195,179,0.6)" : "rgba(255,140,40,0.6)"} seed={r} />}
                <div style={{ position: "absolute", left: 6, bottom: 6, background: "#000", color: "#fff", ...cond, fontSize: 16, padding: "2px 6px" }}>{r}</div>
              </div>
            </div>
          </PopIn>
        </Sequence>
      ))}
      <Sequence from={S(1.15)} durationInFrames={S(T.total - T.end - 1.15)} layout="none">
        <PopIn style={{ left: 610, top: 120 }}>
          <div style={{ ...cond, fontSize: 30, color: P.white, marginBottom: 10 }}>
            Kya sach mein <span style={{ color: P.amber }}>aankhein kharab</span> hoti hain?
          </div>
          <div style={{ width: 560, background: "#000", borderRadius: 14, overflow: "hidden", boxShadow: `0 0 0 3px ${P.amber}, 0 25px 60px rgba(0,0,0,0.6)` }}>
            <div style={{ position: "relative", width: 560, height: 315 }}>
              <Img src={staticFile("a-roll/v1210/face_ref.jpg")} style={{ width: 560, height: 315, objectFit: "cover", objectPosition: "50% 30%" }} />
              <div style={{ position: "absolute", inset: 0, background: "linear-gradient(90deg, rgba(0,0,0,0.75) 0%, rgba(0,0,0,0) 60%)" }} />
              <div style={{ position: "absolute", left: 22, top: 70, ...cond, fontSize: 64, lineHeight: 0.95, color: "#fff", textShadow: "0 4px 12px #000" }}>
                SOORAJ
                <br />
                <span style={{ color: P.amber }}>KA SACH</span>
              </div>
            </div>
          </div>
          <div style={{ display: "inline-block", marginTop: 12, background: P.amber, color: "#000", ...cond, fontSize: 24, padding: "4px 14px" }}>AGLI VIDEO ▶</div>
        </PopIn>
      </Sequence>
      <Sequence from={S(1.9)} durationInFrames={S(T.total - T.end - 1.9)} layout="none">
        <Subscribe />
      </Sequence>
      <AbsoluteFill style={{ background: "#000", opacity: interpolate(f, [S(T.total - T.end) - 10, S(T.total - T.end)], [0, 1], clamp) }} />
    </AbsoluteFill>
  );
};

const Subscribe: React.FC = () => {
  const f = useCurrentFrame();
  const inn = spring({ frame: f, fps: V1210_FPS, config: { damping: 12 } });
  const clicked = f > 16;
  const cur = interpolate(f, [0, 14], [80, 0], { ...clamp, easing: easeOut });
  return (
    <div style={{ position: "absolute", left: 140, top: 664, opacity: inn, transform: `scale(${0.8 + 0.2 * inn})` }}>
      <div style={{ display: "flex", alignItems: "center", gap: 10, background: clicked ? "#333" : P.red, color: "#fff", ...cond, fontSize: 20, padding: "6px 16px", borderRadius: 8 }}>
        {clicked ? "SUBSCRIBED 🔔" : "SUBSCRIBE"}
      </div>
      <div style={{ position: "absolute", left: 70 + cur, top: 18 + cur * 0.4, fontSize: 26, transform: `scale(${f > 14 && f < 19 ? 0.8 : 1})` }}>👆</div>
    </div>
  );
};

// ---------- captions (v2 rule, OUR_STYLE look) ----------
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
    if (cur.length && (cur.length >= 3 || chars > 19 || (prev && w.s - prev.e > 0.3))) flush();
    cur.push(w);
  });
  flush();
  return out.map((c, i) => ({ ...c, e: i + 1 < out.length ? Math.min(out[i + 1].s, c.e + 0.6) : c.e + 0.4 }));
};

const Captions: React.FC<{ words: Word[] }> = ({ words }) => {
  const f = useCurrentFrame();
  const t = f / V1210_FPS;
  if (t >= T.quote - 0.05 || (t > T.dip && t < T.quote)) return null; // quote card already shows these words
  const chunks = buildChunks(words);
  const c = chunks.find((k) => t >= k.s && t < k.e);
  if (!c) return null;
  const local = (t - c.s) * V1210_FPS;
  const pop = interpolate(local, [0, 4], [0.9, 1], clamp);
  const top = t >= T.freeze && t < T.cutD ? 520 : 556;
  return (
    <div style={{ position: "absolute", left: 0, right: 0, top, display: "flex", justifyContent: "center" }}>
      <div style={{ display: "flex", gap: 8, background: P.navy, padding: "6px 14px", borderRadius: 8, transform: `scale(${pop})`, boxShadow: "0 8px 24px rgba(0,0,0,0.4)" }}>
        {c.words.map((w, i) => {
          if (t < w.s - 0.04) return null; // type-in as spoken
          const key = w.text.toLowerCase();
          const isAmber = AMBER_W.has(key);
          const isRed = RED_W.has(key);
          const active = t >= w.s && t < (c.words[i + 1]?.s ?? c.e);
          const boxed = isAmber || isRed;
          return (
            <span
              key={i}
              style={{
                ...cond,
                fontSize: 40,
                lineHeight: 1.15,
                textTransform: "uppercase",
                padding: boxed ? "0 8px" : 0,
                borderRadius: 4,
                background: isRed ? P.red : isAmber ? P.amber : "transparent",
                color: isRed ? "#fff" : isAmber ? "#000" : active ? P.amber : P.white,
              }}
            >
              {w.text.replace(/-/g, " ")}
            </span>
          );
        })}
      </div>
    </div>
  );
};

// ---------- transitions ----------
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
        background: `radial-gradient(ellipse 60% 120% at ${x}% 50%, rgba(255,240,200,1) 0%, rgba(255,176,32,0.95) 25%, rgba(255,110,30,0.7) 45%, rgba(25,195,179,0.45) 70%, rgba(0,0,0,0) 90%)`,
      }}
    />
  );
};
const BlackDip: React.FC<{ from: number; to: number }> = ({ from, to }) => {
  const f = useCurrentFrame();
  const o = interpolate(f, [S(from), S(from) + 2, S(to) - 2, S(to)], [0, 1, 1, 0], clamp);
  return o > 0 ? <AbsoluteFill style={{ background: "#000", opacity: o }} /> : null;
};

// ---------- grade ----------
const Grade: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      <AbsoluteFill style={{ mixBlendMode: "soft-light", opacity: 0.35, background: "linear-gradient(180deg, rgba(255,160,70,0.9) 0%, rgba(120,120,120,0) 50%, rgba(10,80,90,0.9) 100%)" }} />
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at center, rgba(0,0,0,0) 55%, rgba(0,0,0,0.38) 100%)" }} />
      <svg width={W} height={H} style={{ position: "absolute", inset: 0, opacity: 0.05, mixBlendMode: "overlay" }}>
        <filter id="grain">
          <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed={f % 50} />
        </filter>
        <rect width={W} height={H} filter="url(#grain)" />
      </svg>
    </AbsoluteFill>
  );
};

// ---------- audio ----------
const SFX: [number, string, number][] = [
  [0.12, "typing/soft-digital-typing.mp3", 0.25],
  [T.freeze - 0.03, "impact/short-bass-hit.mp3", 0.45],
  [T.freeze, "camera/camera-shutter.mp3", 0.3],
  [T.cutD - 0.25, "whoosh/air-woosh.mp3", 0.35],
  [T.whip - 0.2, "whoosh/fast-whoosh-transition.mp3", 0.3],
  [T.layA, "slide/tech-transition-slide.mp3", 0.18],
  [T.layA + 0.7, "pop/dry-pop-up.mp3", 0.3],
  [T.layB + 0.1, "pop/dry-pop-up.mp3", 0.28],
  [T.layC - 0.2, "whoosh/fast-small-sweep.mp3", 0.3],
  [T.back - 0.25, "whoosh/short-wind-swoosh.mp3", 0.3],
  [T.split, "slide/paper-slide.mp3", 0.35],
  [T.quote, "impact/whoosh-deep-impact.mp3", 0.3],
  [T.punch, "impact/quick-zoom-impact.mp3", 0.25],
  // signature Fact Chip sting (hamesha yahi do)
  [T.fact, "whoosh/fast-small-sweep.mp3", 0.3],
  [T.fact + 0.08, "click/select-click.mp3", 0.4],
  [T.end - 0.2, "whoosh/air-woosh.mp3", 0.3],
  [T.end + 0.05, "pop/dry-pop-up.mp3", 0.25],
  [T.end + 0.28, "pop/dry-pop-up.mp3", 0.25],
  [T.end + 0.52, "pop/dry-pop-up.mp3", 0.25],
  [T.end + 1.15, "pop/hard-pop-click.mp3", 0.3],
  [T.end + 2.45, "click/classic-click.mp3", 0.4],
];

const musicVol = (f: number) => {
  const t = f / V1210_FPS;
  const fadeIn = interpolate(t, [0, 1.5], [0, 1], clamp);
  const fadeOut = interpolate(t, [T.total - 2.5, T.total], [1, 0], clamp);
  const silence = interpolate(t, [T.dip - 0.2, T.dip, T.quote + 0.3, T.quote + 0.8], [1, 0, 0, 1], clamp); // "silence hit"
  const swell = t >= T.end ? interpolate(t, [T.end, T.end + 0.8], [0.1, 0.2], clamp) : 0.1;
  return fadeIn * fadeOut * silence * swell;
};

// ---------- main ----------
export const V1210: React.FC<{ captions?: Caption[] }> = ({ captions = [] }) => {
  const f = useCurrentFrame();
  const t = f / V1210_FPS;
  const words: Word[] = captions.map((c, i) => ({ text: ROMAN[i] ?? c.text.trim(), s: c.startMs / 1000, e: c.endMs / 1000 }));
  const quoteWords = words.filter((w) => w.s >= T.quote - 0.05);
  const whipK = interpolate(f, [S(T.whip) - 4, S(T.whip), S(T.whip) + 4], [0, 1, 0], clamp);
  const whipK2 = interpolate(f, [S(T.layC) - 4, S(T.layC), S(T.layC) + 4], [0, 1, 0], clamp);
  const defocus = interpolate(f, [S(T.speak) - 6, S(T.speak), S(T.speak) + 7], [0, 14, 0], clamp);
  const whipAmt = Math.max(whipK, whipK2) * 60;
  return (
    <AbsoluteFill style={{ background: P.char }}>
      <HBlurDefs amount={whipAmt} />
      <AbsoluteFill style={{ filter: `${whipAmt > 0.5 ? "url(#hblur) " : ""}blur(${defocus}px)` }}>
        {/* --- base speaker (FULL) --- */}
        {(t >= T.cutD && t < T.layC) || t >= T.end ? null : <Speaker />}

        {/* s1 Freeze-frame intro */}
        <Sequence from={S(T.freeze)} durationInFrames={S(T.cutD) - S(T.freeze)}>
          <FreezeIntro />
        </Sequence>

        {/* s2 Layout D: full cutaway + corner bubble (bubble is the Speaker layer, drawn again on top) */}
        <Sequence from={S(T.cutD)} durationInFrames={S(T.whip) - S(T.cutD)}>
          <AbsoluteFill style={{ transform: `translateX(${-whipK * 180}px)` }}>
            <Plate label="Karachi sabzi mandi — wide, dopahar ki dhoop (B&W → colour scanner)" tint="rgba(255,140,40,0.55)" seed="mandi" />
            <Scanner />
          </AbsoluteFill>
        </Sequence>
        <Sequence from={S(T.whip)} durationInFrames={S(T.layA) - S(T.whip) + 12}>
          <AbsoluteFill style={{ transform: `translateX(${whipK * 180}px)` }}>
            <Plate label="Close-up: kaan ke peeche paseena, qameez geeli" tint="rgba(255,90,40,0.5)" seed="sweat" />
          </AbsoluteFill>
        </Sequence>

        {/* s3 Layout A backdrop + right window */}
        <Sequence from={S(T.layA)} durationInFrames={S(T.layB) - S(T.layA) + 12}>
          <SideWindow />
        </Sequence>
        <Sequence from={S(T.end)} durationInFrames={S(T.total - T.end)}>
          <BlurBackdrop freezeAt={S(T.end) - 2} />
        </Sequence>

        {/* speaker on top of plates (bubble / left card / end card) */}
        {(t >= T.cutD && t < T.layC) || t >= T.end ? <Speaker /> : null}

        {/* s5 Layout C */}
        <Sequence from={S(T.layC)} durationInFrames={S(T.back) - S(T.layC)}>
          <CutoutStage />
          <Sequence from={6} durationInFrames={S(2.5)}>
            <SourceChip text="Sooraj: VFX plate (representational)" />
          </Sequence>
        </Sequence>

        {/* s7 Compare split */}
        <Sequence from={S(T.split)} durationInFrames={S(T.speak) - S(T.split)}>
          <CompareSplit />
        </Sequence>

        {/* s9 End screen */}
        <Sequence from={S(T.end)} durationInFrames={S(T.total - T.end)}>
          <EndScreen />
        </Sequence>
      </AbsoluteFill>

      {/* ----- overlays ----- */}
      <Sequence durationInFrames={S(T.freeze)}>
        <DateTag />
      </Sequence>
      <Sequence from={S(T.freeze) + 4} durationInFrames={S(T.cutD) - S(T.freeze) - 4}>
        <LocationTag text="KARACHI, PAKISTAN" />
      </Sequence>
      <Sequence from={S(T.freeze) + 6} durationInFrames={S(T.layA) - S(T.freeze) - 6}>
        <MiniMap />
      </Sequence>
      <Sequence from={S(T.cutD)} durationInFrames={S(T.layA) - S(T.cutD)}>
        <SmallTag text="REPRESENTATIONAL" style={{ left: 40, top: 40 }} />
        <Sequence from={10} durationInFrames={S(2.5)}>
          <SourceChip text="Footage: Karachi mandi (stock)" />
        </Sequence>
      </Sequence>
      <Sequence from={S(T.layA) + 20} durationInFrames={S(T.layB) - S(T.layA) - 20}>
        <GlossaryPop />
      </Sequence>
      <Sequence from={S(T.layB) + 6} durationInFrames={S(T.layC) - S(T.layB) - 6}>
        <CounterBadge />
        <FloatCard />
      </Sequence>
      <Sequence from={S(T.quote)} durationInFrames={S(T.end) - S(T.quote)}>
        <PinnedQuote words={quoteWords} />
      </Sequence>
      <Sequence from={S(T.fact)} durationInFrames={S(T.end) - S(T.fact)}>
        <FactChip />
      </Sequence>
      <ProgressBar />
      <Captions words={words} />

      {/* ----- transitions ----- */}
      <WhiteFlash at={T.freeze} />
      <LightLeak at={T.cutD} />
      <LightLeak at={T.back} />
      <LightLeak at={T.end} />
      <BlackDip from={T.dip} to={T.quote} />

      <Grade />

      {/* ----- audio ----- */}
      <Audio src={staticFile(VID)} />
      <Audio src={staticFile("music/mixkit/curiosity-staring-at-night-sky.mp3")} volume={(fr) => musicVol(fr)} />
      {SFX.map(([at, file, vol], i) => (
        <Sequence key={i} from={Math.max(0, S(at))} durationInFrames={S(3)}>
          <Audio src={staticFile(`sfx-library/${file}`)} volume={vol} />
        </Sequence>
      ))}
    </AbsoluteFill>
  );
};

const Scanner: React.FC = () => {
  const f = useCurrentFrame();
  const y = interpolate(f, [6, 40], [0, H], clamp);
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ backdropFilter: "grayscale(1) brightness(0.8)", clipPath: `inset(${y}px 0 0 0)` }} />
      {y > 0 && y < H ? <div style={{ position: "absolute", left: 0, top: y - 2, width: W, height: 4, background: P.teal, boxShadow: `0 0 24px 6px ${P.teal}` }} /> : null}
    </AbsoluteFill>
  );
};

const SideWindow: React.FC = () => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const inn = interpolate(f, [2, 14], [0, 1], { ...clamp, easing: easeOut });
  const out = interpolate(f, [durationInFrames - 14, durationInFrames - 2], [0, 1], { ...clamp, easing: easeOut });
  const x = 580 + (1 - inn) * 720 + out * 720;
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ opacity: inn * (1 - out) }}>
        <BlurBackdrop offset={S(T.layA)} />
      </AbsoluteFill>
      <div style={{ position: "absolute", left: x, top: 70, width: 660, height: 580, borderRadius: 24, overflow: "hidden", transform: "rotate(-1.5deg)", boxShadow: "0 25px 60px rgba(0,0,0,0.6)" }}>
        <Plate label="Akram bhai ki rehri — tamatar tol rahe hain" tint="rgba(224,38,47,0.5)" seed="rehri" push={0.04} />
      </div>
    </AbsoluteFill>
  );
};
