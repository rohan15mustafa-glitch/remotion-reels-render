import React, { useEffect, useState } from "react";
import { geoMercator, geoPath } from "d3-geo";
import { feature } from "topojson-client";
import { evolvePath } from "@remotion/paths";
import {
  AbsoluteFill,
  cancelRender,
  continueRender,
  delayRender,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { C } from "./Scenes2D";

// Documentary toolkit — sab 2D, desi storybook style (saaf outline, soft shadow, paper feel).
// Research: lower thirds, Ken Burns, animated maps + pins + routes, timelines, highlighted
// quotes/documents, callouts/arrows, data charts, VS comparison, chapter cards, cut-out figures, grain.

const FONT = "Arial Black, Arial, sans-serif";
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const easeOut = (x: number) => 1 - Math.pow(1 - Math.min(1, Math.max(0, x)), 3);

// ---------- Paper background + grain ----------
export const Paper: React.FC<{ color?: string; children?: React.ReactNode }> = ({ color = "#F1E4C8", children }) => (
  <AbsoluteFill style={{ background: color }}>
    <AbsoluteFill style={{ background: "radial-gradient(ellipse at center, rgba(255,255,255,0.35) 0%, rgba(0,0,0,0) 55%, rgba(80,50,20,0.28) 100%)" }} />
    {children}
    <Grain />
  </AbsoluteFill>
);

export const Grain: React.FC<{ opacity?: number }> = ({ opacity = 0.09 }) => {
  const f = useCurrentFrame();
  return (
    <svg width="100%" height="100%" style={{ position: "absolute", inset: 0, opacity, mixBlendMode: "multiply", pointerEvents: "none" }}>
      <filter id={`grain${f % 4}`}>
        <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed={f % 4} />
        <feColorMatrix type="saturate" values="0" />
      </filter>
      <rect width="100%" height="100%" filter={`url(#grain${f % 4})`} />
    </svg>
  );
};

// ---------- Cut-out wrapper: white outline + soft shadow + halki wobble ----------
export const Cutout: React.FC<{ children: React.ReactNode; wobble?: number; style?: React.CSSProperties }> = ({ children, wobble = 1.2, style }) => {
  const f = useCurrentFrame();
  return (
    <div
      style={{
        filter: "drop-shadow(0 0 0 white) drop-shadow(3px 0 0 white) drop-shadow(-3px 0 0 white) drop-shadow(0 3px 0 white) drop-shadow(0 -3px 0 white) drop-shadow(6px 10px 8px rgba(0,0,0,0.35))",
        transform: `rotate(${Math.sin(f / 11) * wobble}deg)`,
        ...style,
      }}
    >
      {children}
    </div>
  );
};

// ---------- Lower third: naam + role + saal (captions ke upar, left) ----------
export const LowerThird: React.FC<{ name: string; role: string; year?: string; color?: string }> = ({ name, role, year, color = C.maroon }) => {
  const f = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const inn = spring({ frame: f, fps, config: { damping: 14, stiffness: 160 } });
  const out = interpolate(f, [durationInFrames - 8, durationInFrames], [0, 1], clamp);
  const x = (1 - inn) * -520 + out * -520;
  return (
    <div style={{ position: "absolute", left: 60, top: 450, transform: `translateX(${x}px)`, display: "flex", alignItems: "stretch" }}>
      <div style={{ width: 14, background: C.mustard, border: `4px solid ${C.out}`, borderRight: "none", borderRadius: "8px 0 0 8px" }} />
      <div style={{ background: color, border: `4px solid ${C.out}`, padding: "10px 26px 12px", borderRadius: "0 10px 10px 0", boxShadow: "0 8px 0 rgba(0,0,0,0.35)" }}>
        <div style={{ fontFamily: FONT, fontSize: 38, color: "white", lineHeight: 1.05 }}>{name}</div>
        <div style={{ fontFamily: "Arial, sans-serif", fontWeight: 700, fontSize: 22, color: "#FFE6B0", marginTop: 4 }}>
          {role}
          {year ? <span style={{ marginLeft: 12, background: C.mustard, color: C.out, padding: "1px 10px", borderRadius: 6 }}>{year}</span> : null}
        </div>
      </div>
    </div>
  );
};

// ---------- Chapter card ----------
export const ChapterCard: React.FC<{ num: number | string; title: string }> = ({ num, title }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const a = spring({ frame: f, fps, config: { damping: 12 } });
  const b = spring({ frame: f - 6, fps, config: { damping: 12 } });
  return (
    <Paper color="#1F2A44">
      <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", flexDirection: "column" }}>
        <div style={{ fontFamily: FONT, fontSize: 30, letterSpacing: 8, color: C.mustard, opacity: a, transform: `translateY(${(1 - a) * 30}px)` }}>{num === "" ? "" : `CHAPTER ${num}`}</div>
        <div style={{ fontFamily: FONT, fontSize: 84, color: "white", textAlign: "center", maxWidth: 1050, opacity: b, transform: `scale(${0.85 + b * 0.15})`, WebkitTextStroke: `3px ${C.out}`, paintOrder: "stroke" }}>{title}</div>
        <div style={{ height: 8, width: interpolate(f, [8, 22], [0, 360], clamp), background: C.mustard, marginTop: 18, borderRadius: 4 }} />
      </AbsoluteFill>
    </Paper>
  );
};

// ---------- Highlighted quote / document ----------
export const HighlightQuote: React.FC<{ text: string; highlight: string[]; source?: string }> = ({ text, highlight, source }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const card = spring({ frame: f, fps, config: { damping: 14 } });
  const words = text.split(" ");
  let hi = 0;
  return (
    <Paper>
      <AbsoluteFill style={{ justifyContent: "center", alignItems: "center" }}>
        <Cutout style={{ transform: `rotate(-1.5deg) translateY(${(1 - card) * 300}px)` }}>
          <div style={{ width: 900, background: "#FFFDF6", border: `4px solid ${C.out}`, borderRadius: 6, padding: "44px 56px" }}>
            <div style={{ fontFamily: "Georgia, serif", fontSize: 44, lineHeight: 1.45, color: "#2A2A2A" }}>
              {words.map((w, i) => {
                const clean = w.replace(/[.,!?"“”]/g, "").toLowerCase();
                const isHi = highlight.some((h) => h.toLowerCase() === clean);
                const start = 10 + (isHi ? hi++ : 0) * 8;
                const p = interpolate(f, [start, start + 8], [0, 100], clamp);
                return (
                  <span key={i} style={isHi ? { background: `linear-gradient(90deg, rgba(255,214,0,0.85) ${p}%, transparent ${p}%)`, padding: "0 4px", borderRadius: 4, fontWeight: 700 } : undefined}>
                    {w}{" "}
                  </span>
                );
              })}
            </div>
            {source ? <div style={{ marginTop: 22, fontFamily: "Arial, sans-serif", fontWeight: 700, fontSize: 22, color: C.maroon }}>— {source}</div> : null}
          </div>
        </Cutout>
      </AbsoluteFill>
    </Paper>
  );
};

// ---------- Callout: gol ghera + teer + label (kisi bhi cheez ki taraf ishara) ----------
export const Callout: React.FC<{ x: number; y: number; r?: number; label: string; side?: "left" | "right"; color?: string }> = ({ x, y, r = 70, label, side = "right", color = "#FF3B30" }) => {
  const f = useCurrentFrame();
  const circle = `M ${x + r} ${y} A ${r} ${r * 0.85} 0 1 1 ${x + r - 1} ${y - 8}`;
  const dir = side === "right" ? 1 : -1;
  const ax = x + dir * (r + 150);
  const ay = y - r - 60;
  const arrow = `M ${ax} ${ay} Q ${x + dir * (r + 40)} ${ay - 10} ${x + dir * r * 0.8} ${y - r * 0.7}`;
  const c = evolvePath(interpolate(f, [0, 10], [0, 1], clamp), circle);
  const a = evolvePath(interpolate(f, [8, 16], [0, 1], clamp), arrow);
  const lab = spring({ frame: f - 14, fps: 30, config: { damping: 12 } });
  return (
    <svg viewBox="0 0 1280 720" style={{ position: "absolute", inset: 0 }}>
      <path d={circle} fill="none" stroke={color} strokeWidth={8} strokeLinecap="round" strokeDasharray={c.strokeDasharray} strokeDashoffset={c.strokeDashoffset} />
      <path d={arrow} fill="none" stroke={color} strokeWidth={7} strokeLinecap="round" strokeDasharray={a.strokeDasharray} strokeDashoffset={a.strokeDashoffset} />
      <g transform={`translate(${ax},${ay - 10}) scale(${lab})`}>
        <rect x={side === "right" ? 0 : -260} y={-44} width={260} height={56} rx={10} fill={color} stroke={C.out} strokeWidth={4} />
        <text x={side === "right" ? 130 : -130} y={-6} textAnchor="middle" fontFamily={FONT} fontSize={28} fill="white">{label}</text>
      </g>
    </svg>
  );
};

// ---------- Timeline ----------
export const Timeline: React.FC<{ items: { year: string; label: string }[]; active?: number; title?: string }> = ({ items, active = items.length - 1, title }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const n = items.length;
  const x0 = 140, x1 = 1140, y = 380;
  const line = interpolate(f, [0, 18], [0, 1], clamp);
  const xs = items.map((_, i) => x0 + ((x1 - x0) * i) / Math.max(1, n - 1));
  const marker = active > 0 ? interpolate(f, [18, 18 + active * 8], [xs[0], xs[active]], clamp) : xs[0];
  return (
    <Paper>
      <svg viewBox="0 0 1280 720" style={{ position: "absolute", inset: 0 }}>
        {title ? <text x={640} y={130} textAnchor="middle" fontFamily={FONT} fontSize={44} fill={C.out}>{title}</text> : null}
        <line x1={x0} y1={y} x2={x0 + (x1 - x0) * line} y2={y} stroke={C.out} strokeWidth={10} strokeLinecap="round" />
        {items.map((it, i) => {
          const s = spring({ frame: f - 6 - i * 5, fps, config: { damping: 10, stiffness: 180 } });
          const on = i <= active && Math.abs(marker - xs[i]) < 1 ? 1 : i < active ? 0.6 : 0.35;
          return (
            <g key={i} transform={`translate(${xs[i]},${y}) scale(${s})`}>
              <circle r={22} fill={i === active ? C.mustard : "#FFFDF6"} stroke={C.out} strokeWidth={5} />
              <text y={i % 2 ? 80 : -48} textAnchor="middle" fontFamily={FONT} fontSize={40} fill={i === active ? C.maroon : C.out}>{it.year}</text>
              <text y={i % 2 ? 116 : -98} textAnchor="middle" fontFamily="Arial, sans-serif" fontWeight={700} fontSize={22} fill={C.out} opacity={0.5 + on * 0.5}>{it.label}</text>
            </g>
          );
        })}
        <circle cx={marker} cy={y} r={34 + Math.sin(f / 4) * 4} fill="none" stroke={C.shirt} strokeWidth={6} />
      </svg>
    </Paper>
  );
};

// ---------- Bar chart ----------
export const BarChart: React.FC<{ title: string; bars: { label: string; value: number; color?: string }[]; unit?: string }> = ({ title, bars, unit = "" }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const max = Math.max(...bars.map((b) => b.value));
  const bw = Math.min(170, 820 / bars.length);
  const gap = (1000 - bw * bars.length) / (bars.length + 1);
  return (
    <Paper>
      <svg viewBox="0 0 1280 720" style={{ position: "absolute", inset: 0 }}>
        <text x={640} y={110} textAnchor="middle" fontFamily={FONT} fontSize={46} fill={C.out}>{title}</text>
        <line x1={140} y1={560} x2={1140} y2={560} stroke={C.out} strokeWidth={6} />
        {bars.map((b, i) => {
          const g = spring({ frame: f - 6 - i * 6, fps, config: { damping: 15, stiffness: 90 } });
          const h = (b.value / max) * 360 * g;
          const x = 140 + gap + i * (bw + gap);
          const v = b.value * g;
          return (
            <g key={i}>
              <rect x={x} y={560 - h} width={bw} height={h} rx={8} fill={b.color ?? [C.blue, C.mustard, C.shirt, C.green, C.maroon][i % 5]} stroke={C.out} strokeWidth={5} />
              <text x={x + bw / 2} y={560 - h - 16} textAnchor="middle" fontFamily={FONT} fontSize={34} fill={C.out}>
                {Number.isInteger(b.value) ? Math.round(v).toLocaleString() : v.toFixed(1)}{unit}
              </text>
              <text x={x + bw / 2} y={600} textAnchor="middle" fontFamily="Arial, sans-serif" fontWeight={700} fontSize={24} fill={C.out}>{b.label}</text>
            </g>
          );
        })}
      </svg>
    </Paper>
  );
};

// ---------- VS comparison (split screen) ----------
export const Versus: React.FC<{ left: { title: string; sub?: string; color?: string; art?: React.ReactNode }; right: { title: string; sub?: string; color?: string; art?: React.ReactNode } }> = ({ left, right }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const a = spring({ frame: f, fps, config: { damping: 14 } });
  const v = spring({ frame: f - 10, fps, config: { damping: 8, stiffness: 200 } });
  const side = (s: typeof left, dir: number) => (
    <div style={{ position: "absolute", top: 0, bottom: 0, width: "50%", left: dir < 0 ? 0 : "50%", background: s.color ?? (dir < 0 ? C.blue : C.shirt), transform: `translateX(${(1 - a) * dir * 700}px)`, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", borderLeft: dir > 0 ? `6px solid ${C.out}` : undefined }}>
      {s.art ? <div style={{ marginBottom: 20 }}>{s.art}</div> : null}
      <div style={{ fontFamily: FONT, fontSize: 60, color: "white", WebkitTextStroke: `3px ${C.out}`, paintOrder: "stroke", textAlign: "center" }}>{s.title}</div>
      {s.sub ? <div style={{ fontFamily: "Arial, sans-serif", fontWeight: 700, fontSize: 28, color: "white", marginTop: 10 }}>{s.sub}</div> : null}
    </div>
  );
  return (
    <AbsoluteFill>
      {side(left, -1)}
      {side(right, 1)}
      <AbsoluteFill style={{ justifyContent: "center", alignItems: "center" }}>
        <div style={{ width: 130, height: 130, borderRadius: 65, background: C.mustard, border: `6px solid ${C.out}`, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: FONT, fontSize: 54, color: C.out, transform: `scale(${v}) rotate(${(1 - v) * -90}deg)` }}>VS</div>
      </AbsoluteFill>
      <Grain />
    </AbsoluteFill>
  );
};

// ---------- Animated map: countries highlight, pins, route, camera zoom ----------
type Geo = { type: string; features: { properties: { name: string }; geometry: unknown }[] };
let worldCache: Geo | null = null;
export const MapScene: React.FC<{
  center: [number, number]; // [lon, lat]
  zoomFrom?: number;
  zoomTo?: number;
  highlight?: string[];
  pins?: { lon: number; lat: number; label: string }[];
  route?: [number, number][];
  title?: string;
  zoomFrames?: number;
}> = ({ center, zoomFrom = 1, zoomTo = 3, highlight = [], pins = [], route, title, zoomFrames = 45 }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const [world, setWorld] = useState<Geo | null>(worldCache);
  const [handle] = useState(() => (worldCache ? null : delayRender("world map")));
  useEffect(() => {
    if (worldCache) return;
    fetch(staticFile("maps/countries-110m.json"))
      .then((r) => r.json())
      .then((topo) => {
        worldCache = feature(topo, topo.objects.countries) as unknown as Geo;
        setWorld(worldCache);
        if (handle !== null) continueRender(handle);
      })
      .catch((e) => cancelRender(e));
  }, [handle]);
  if (!world) return null;
  const z = zoomFrom + (zoomTo - zoomFrom) * easeOut(f / zoomFrames);
  const proj = geoMercator().scale(200 * z).center(center).translate([640, 380]);
  const path = geoPath(proj);
  const hl = interpolate(f, [6, 18], [0, 1], clamp);
  const routeD = route ? path({ type: "LineString", coordinates: route } as never) ?? "" : "";
  const ev = routeD ? evolvePath(interpolate(f, [14, 40], [0, 1], clamp), routeD) : null;
  return (
    <Paper color="#BFD9E8">
      <svg viewBox="0 0 1280 720" style={{ position: "absolute", inset: 0 }}>
        {world.features.map((ft, i) => {
          const on = highlight.includes(ft.properties.name);
          return <path key={i} d={path(ft as never) ?? ""} fill={on ? `rgba(227,167,47,${0.35 + hl * 0.65})` : "#F3E7CC"} stroke={C.out} strokeWidth={on ? 3.5 : 1.6} strokeLinejoin="round" />;
        })}
        {ev ? <path d={routeD} fill="none" stroke={C.shirt} strokeWidth={6} strokeLinecap="round" strokeDasharray={ev.strokeDasharray} strokeDashoffset={ev.strokeDashoffset} /> : null}
        {pins.map((p, i) => {
          const xy = proj([p.lon, p.lat]);
          if (!xy) return null;
          const s = spring({ frame: f - 10 - i * 6, fps, config: { damping: 9, stiffness: 200 } });
          return (
            <g key={i} transform={`translate(${xy[0]},${xy[1] - (1 - s) * 80})`} opacity={s}>
              <path d="M0,0 C-18,-26 -22,-34 -22,-44 A22,22 0 1 1 22,-44 C22,-34 18,-26 0,0Z" fill={C.shirt} stroke={C.out} strokeWidth={4} />
              <circle cy={-44} r={8} fill="white" stroke={C.out} strokeWidth={3} />
              <g transform="translate(0,-82)">
                <rect x={-p.label.length * 9 - 14} y={-26} width={p.label.length * 18 + 28} height={38} rx={8} fill="white" stroke={C.out} strokeWidth={3} />
                <text textAnchor="middle" y={2} fontFamily={FONT} fontSize={24} fill={C.out}>{p.label}</text>
              </g>
            </g>
          );
        })}
      </svg>
      {title ? (
        <div style={{ position: "absolute", top: "7%", left: "50%", transform: "translateX(-50%)", background: C.out, color: "white", fontFamily: FONT, fontSize: 36, padding: "6px 22px", borderRadius: 8 }}>{title}</div>
      ) : null}
    </Paper>
  );
};

// ---------- Big stat (number + label) ----------
export const BigStat: React.FC<{ value: number; prefix?: string; suffix?: string; label: string; color?: string }> = ({ value, prefix = "", suffix = "", label, color = C.maroon }) => {
  const f = useCurrentFrame();
  const v = value * easeOut(f / 30);
  return (
    <Paper>
      <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", flexDirection: "column" }}>
        <div style={{ fontFamily: FONT, fontSize: 150, color, WebkitTextStroke: `5px ${C.out}`, paintOrder: "stroke", textShadow: "0 10px 0 rgba(0,0,0,0.25)" }}>
          {prefix}
          {Math.round(v).toLocaleString()}
          {suffix}
        </div>
        <div style={{ fontFamily: FONT, fontSize: 40, color: C.out, marginTop: 6 }}>{label}</div>
      </AbsoluteFill>
    </Paper>
  );
};
