import React from "react";
import { AbsoluteFill, interpolate, random, useCurrentFrame, useVideoConfig } from "remotion";
import { Actor } from "./Actor";
import { C, Label } from "./Scenes2D";
import { Grain } from "./DocKit";

// Chaand / zameen wale 2D animated science scenes (sab code se, desi storybook style).
export type AstroKind =
  | "moonstop"
  | "moonbreak"
  | "approach"
  | "orbit"
  | "bary"
  | "ellipse"
  | "wobble"
  | "away"
  | "bulge"
  | "newton"
  | "throw"
  | "laser"
  | "seesaw"
  | "tug"
  | "ant"
  | "volcano"
  | "tide"
  | "seasky";
export type AstroSpec = { kind: AstroKind; label?: string; labelColor?: string; phase?: number; text?: string };

const SW = 4;
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const ease = (x: number) => 1 - Math.pow(1 - Math.min(1, Math.max(0, x)), 3);
const Svg: React.FC<{ children: React.ReactNode }> = ({ children }) => (
  <svg viewBox="0 0 1280 720" width="100%" height="100%" style={{ position: "absolute", inset: 0 }}>
    {children}
  </svg>
);
const Stars: React.FC<{ n?: number }> = ({ n = 90 }) => {
  const f = useCurrentFrame();
  return (
    <>
      <rect x={-50} y={-50} width={1400} height={820} fill="#0B1430" />
      {[...Array(n)].map((_, i) => (
        <circle key={i} cx={random(`ax${i}`) * 1280} cy={random(`ay${i}`) * 720} r={random(`ar${i}`) * 2.2 + 0.4} fill="white" opacity={0.3 + 0.7 * Math.abs(Math.sin(f / 8 + i))} />
      ))}
    </>
  );
};
export const Earth: React.FC<{ x: number; y: number; r: number; spin?: boolean }> = ({ x, y, r, spin = true }) => {
  const f = useCurrentFrame();
  const id = `ec${Math.round(x)}${Math.round(y)}${Math.round(r)}`;
  const o = spin ? (f * 1.2) % (r * 4) : 0;
  return (
    <g>
      <defs>
        <clipPath id={id}>
          <circle cx={x} cy={y} r={r} />
        </clipPath>
      </defs>
      <circle cx={x} cy={y} r={r * 1.12} fill="#4FA3FF" opacity={0.15} />
      <circle cx={x} cy={y} r={r} fill={C.blue} />
      <g clipPath={`url(#${id})`} fill={C.green} stroke={C.out} strokeWidth={SW * 0.8}>
        {[0, r * 4].map((k) => (
          <g key={k} transform={`translate(${x - r * 2 - o + k},${y})`}>
            <path d={`M${r * 0.4},${-r * 0.5} q${r * 0.5},${-r * 0.4} ${r},0 q${r * 0.2},${r * 0.4} ${-r * 0.3},${r * 0.6} q${-r * 0.6},${r * 0.1} ${-r * 0.7},${-r * 0.6}z`} />
            <path d={`M${r * 1.8},${r * 0.1} q${r * 0.5},${-r * 0.2} ${r * 0.7},${r * 0.3} q0,${r * 0.5} ${-r * 0.5},${r * 0.5} q${-r * 0.4},${-r * 0.2} ${-r * 0.2},${-r * 0.8}z`} />
            <path d={`M${r * 2.6},${-r * 0.7} q${r * 0.6},${-r * 0.1} ${r * 0.9},${r * 0.3} q${-r * 0.2},${r * 0.4} ${-r * 0.7},${r * 0.2}z`} />
          </g>
        ))}
        <circle cx={x + r * 0.35} cy={y + r * 0.35} r={r} fill="#0B1430" stroke="none" opacity={0.25} />
      </g>
      <circle cx={x} cy={y} r={r} fill="none" stroke={C.out} strokeWidth={SW + 1} />
    </g>
  );
};
export const Moon: React.FC<{ x: number; y: number; r: number; crack?: number }> = ({ x, y, r, crack = 0 }) => (
  <g transform={`translate(${x},${y})`} stroke={C.out} strokeWidth={SW}>
    <circle r={r * 1.25} fill="#FFF6D8" opacity={0.12} stroke="none" />
    <circle r={r} fill="#E7E2D3" />
    <circle cx={-r * 0.3} cy={-r * 0.25} r={r * 0.17} fill="#CFC8B4" strokeWidth={2} />
    <circle cx={r * 0.35} cy={r * 0.25} r={r * 0.24} fill="#CFC8B4" strokeWidth={2} />
    <circle cx={-r * 0.12} cy={r * 0.48} r={r * 0.11} fill="#CFC8B4" strokeWidth={2} />
    <circle cx={r * 0.25} cy={-r * 0.5} r={r * 0.09} fill="#CFC8B4" strokeWidth={2} />
    {crack > 0 ? (
      <path
        d={`M${-r * 0.9},${-r * 0.2} L${-r * 0.4},${-r * 0.05} L${-r * 0.1},${-r * 0.35} L${r * 0.3},${-r * 0.1} L${r * 0.6},${-r * 0.4} L${r * 0.95},${-r * 0.3} M${-r * 0.1},${-r * 0.35} L${0},${r * 0.3} L${-r * 0.3},${r * 0.8}`}
        fill="none"
        strokeWidth={5}
        strokeDasharray={r * 6}
        strokeDashoffset={r * 6 * (1 - crack)}
      />
    ) : null}
  </g>
);
const Arrow: React.FC<{ x1: number; y1: number; x2: number; y2: number; color?: string; w?: number; label?: string }> = ({ x1, y1, x2, y2, color = "#FFD400", w = 7, label }) => {
  const a = Math.atan2(y2 - y1, x2 - x1);
  const h = 22;
  return (
    <g>
      <line x1={x1} y1={y1} x2={x2} y2={y2} stroke={C.out} strokeWidth={w + 6} strokeLinecap="round" />
      <line x1={x1} y1={y1} x2={x2} y2={y2} stroke={color} strokeWidth={w} strokeLinecap="round" />
      <path
        d={`M${x2 + Math.cos(a) * 8},${y2 + Math.sin(a) * 8} L${x2 - Math.cos(a - 0.5) * h},${y2 - Math.sin(a - 0.5) * h} L${x2 - Math.cos(a + 0.5) * h},${y2 - Math.sin(a + 0.5) * h} Z`}
        fill={color}
        stroke={C.out}
        strokeWidth={3}
      />
      {label ? (
        <text x={(x1 + x2) / 2} y={(y1 + y2) / 2 - 18} textAnchor="middle" fontFamily="Arial Black" fontSize={26} fill="white" stroke={C.out} strokeWidth={6} paintOrder="stroke">
          {label}
        </text>
      ) : null}
    </g>
  );
};
const Tag: React.FC<{ x: number; y: number; text: string; color?: string; size?: number }> = ({ x, y, text, color = "white", size = 30 }) => (
  <text x={x} y={y} textAnchor="middle" fontFamily="Arial Black" fontSize={size} fill={color} stroke={C.out} strokeWidth={7} paintOrder="stroke">
    {text}
  </text>
);

export const AstroScene: React.FC<{ spec: AstroSpec }> = ({ spec }) => {
  const f = useCurrentFrame();
  const { durationInFrames: D } = useVideoConfig();
  const p = f / D;
  const k = spec.kind;
  let body: React.ReactNode = null;

  if (k === "moonstop") {
    // chaand aasmaan mein chal raha hai, phir jhatke se ruk jata hai; chhat par larka hairan
    const stopAt = 0.35;
    const mv = Math.min(p, stopAt) / stopAt;
    const mx = 360 + mv * 420;
    const my = 330 - Math.sin(mv * Math.PI * 0.6) * 60;
    const stopped = p > stopAt;
    const ring = stopped ? (p - stopAt) * D : 0;
    body = (
      <>
        <rect x={-50} y={-50} width={1400} height={820} fill="#16213E" />
        {[...Array(60)].map((_, i) => (
          <circle key={i} cx={random(`nx${i}`) * 1280} cy={random(`ny${i}`) * 450} r={random(`nr${i}`) * 2 + 0.5} fill="white" opacity={0.4 + 0.6 * Math.abs(Math.sin(f / 6 + i))} />
        ))}
        {!stopped ? <path d={`M${mx - 160},${my + 30} Q${mx - 80},${my + 8} ${mx - 60},${my}`} stroke="white" strokeWidth={10} opacity={0.15} fill="none" strokeLinecap="round" /> : null}
        <Moon x={mx} y={my} r={70} />
        {stopped ? (
          <>
            <circle cx={mx} cy={my} r={80 + ring * 4} fill="none" stroke="#FF4D4D" strokeWidth={6} opacity={Math.max(0, 1 - ring / 18)} />
            <g transform={`translate(${mx + 120},${my - 70}) scale(${Math.min(1, ring / 6)})`}>
              <rect x={-70} y={-30} width={140} height={60} rx={10} fill="#FF4D4D" stroke={C.out} strokeWidth={5} />
              <Tag x={0} y={12} text="STOP" size={34} />
            </g>
          </>
        ) : null}
        {[...Array(8)].map((_, i) => (
          <rect key={i} x={i * 170 - 30} y={430 + (i % 3) * 30} width={150} height={300} fill="#24304F" stroke={C.out} strokeWidth={4} />
        ))}
        <rect x={-50} y={590} width={1400} height={200} fill="#6B5A4A" stroke={C.out} strokeWidth={4} />
        <Actor x={300} y={640} s={0.62} action={stopped ? "shock" : "lookup"} expr={stopped ? "shock" : "curious"} facing={1} />
      </>
    );
  }

  if (k === "moonbreak") {
    // Roche limit: chaand tootna shuru, tukde ring banate hain
    const cr = interpolate(p, [0.05, 0.4], [0, 1], clamp);
    const sp = interpolate(p, [0.35, 1], [0, 1], clamp);
    body = (
      <>
        <Stars />
        <Earth x={260} y={560} r={300} />
        <g transform={`translate(800,260)`}>
          {[...Array(26)].map((_, i) => {
            const ang = random(`ba${i}`) * Math.PI * 2;
            const d = sp * (80 + random(`bd${i}`) * 260);
            return (
              <path
                key={i}
                d={`M0,-14 L13,-4 L9,12 L-8,13 L-14,-2 Z`}
                transform={`translate(${Math.cos(ang) * d},${Math.sin(ang) * d * 0.45}) rotate(${f * (3 + i)}) scale(${0.6 + random(`bs${i}`) * 1.3})`}
                fill="#CFC8B4"
                stroke={C.out}
                strokeWidth={3}
                opacity={sp > 0 ? 1 : 0}
              />
            );
          })}
          <g transform={`scale(${1 - sp * 0.35})`}>
            <Moon x={0} y={0} r={120} crack={cr} />
          </g>
        </g>
      </>
    );
  }

  if (k === "approach") {
    const t = ease(p);
    const mr = 40 + t * 150;
    const mx = 1100 - t * 430;
    const sh = p > 0.75 ? Math.sin(f * 2.3) * 8 * (p - 0.75) * 4 : 0;
    body = (
      <g transform={`translate(${sh},${sh * 0.6})`}>
        <Stars />
        <Earth x={300} y={380} r={230} />
        <Moon x={mx} y={300 + t * 40} r={mr} crack={interpolate(p, [0.7, 1], [0, 1], clamp)} />
        <Arrow x1={mx - mr - 30} y1={330} x2={mx - mr - 130} y2={350} color="#FF4D4D" />
      </g>
    );
  }

  if (k === "orbit" || k === "bary" || k === "ellipse" || k === "wobble" || k === "away" || k === "bulge") {
    const cx = 640;
    const cy = 380;
    const ang = f * (k === "ellipse" ? 0 : 0.035) + (spec.phase ?? 0);
    let R = 260;
    let ex = cx;
    let ey = cy;
    let mx = 0;
    let my = 0;
    let path: React.ReactNode = null;
    let extra: React.ReactNode = null;
    if (k === "ellipse") {
      // lamba ande jaisa raasta, zameen focus par, qareeb aate hi tez
      const M = f * 0.05;
      let E = M;
      for (let i = 0; i < 5; i++) E = M + 0.6 * Math.sin(E);
      const a = 420;
      const b = 230;
      const ox = 500;
      mx = ox + a * Math.cos(E);
      my = cy + b * Math.sin(E);
      ex = ox + Math.sqrt(a * a - b * b);
      ey = cy;
      path = <ellipse cx={ox} cy={cy} rx={a} ry={b} fill="none" stroke="white" strokeWidth={4} strokeDasharray="14 14" opacity={0.6} />;
    } else {
      if (k === "away") R = 200 + p * 170;
      const tilt = k === "wobble" ? Math.sin(f / 14) * 0.35 : 0;
      mx = cx + R * Math.cos(ang);
      my = cy + R * Math.sin(ang) * (0.42 + tilt);
      path = <ellipse cx={cx} cy={cy} rx={R} ry={R * (0.42 + tilt)} fill="none" stroke={k === "wobble" ? "#FFD400" : "white"} strokeWidth={4} strokeDasharray="14 14" opacity={0.6} />;
      if (k === "bary") {
        const bx = cx + 0.74 * 60 * Math.cos(ang);
        const by = cy + 0.74 * 60 * Math.sin(ang) * 0.42;
        ex = cx - (bx - cx) * 1.6;
        ey = cy - (by - cy) * 1.6;
        extra = (
          <>
            <circle cx={cx} cy={cy} r={11} fill="#FF4D4D" stroke={C.out} strokeWidth={3} />
            <Tag x={cx} y={cy + 52} text="BALANCE POINT" size={22} color="#FFD400" />
          </>
        );
      }
      if (k === "away") extra = <Arrow x1={mx} y1={my} x2={mx + (mx - cx) * 0.25} y2={my + (my - cy) * 0.25} color="#FF4D4D" label="+4 cm/saal" />;
      if (k === "bulge")
        extra = (
          <>
            <ellipse cx={cx} cy={cy} rx={175} ry={140} fill="#4FA3FF" opacity={0.45} stroke={C.out} strokeWidth={3} transform={`rotate(${(ang * 180) / Math.PI + 14},${cx},${cy})`} />
            <Arrow x1={mx - Math.sin(ang) * 0} y1={my} x2={mx - Math.sin(ang) * 120} y2={my + Math.cos(ang) * 50} color="#3DFF8A" label="DHAKKA" />
          </>
        );
    }
    const behind = my < cy && k !== "ellipse";
    const moonEl = <Moon x={mx} y={my} r={k === "bulge" ? 46 : 52} />;
    const velArrow =
      k === "orbit" && spec.phase !== undefined ? (
        <>
          <Arrow x1={mx} y1={my} x2={mx - Math.sin(ang) * 150} y2={my + Math.cos(ang) * 63} color="#3DFF8A" label="1 km/sec" />
          <Arrow x1={mx} y1={my} x2={mx + (cx - mx) * 0.35} y2={my + (cy - my) * 0.35} color="#FF4D4D" />
        </>
      ) : null;
    body = (
      <>
        <Stars />
        {path}
        {behind ? moonEl : null}
        {k === "bulge" ? extra : null}
        <Earth x={ex} y={ey} r={k === "bulge" ? 130 : 120} />
        {k !== "bulge" ? extra : null}
        {!behind ? moonEl : null}
        {velArrow}
      </>
    );
  }

  if (k === "newton") {
    // Pahaad se gend: har baar zyada zor, aakhir mein poora chakkar (orbit)
    const cx = 640;
    const cy = 470;
    const r = 230;
    const shots = [0.35, 0.9, 2 * Math.PI];
    const ph = spec.phase ?? 0;
    const per = 1 / 3;
    body = (
      <>
        <Stars n={60} />
        <Earth x={cx} y={cy} r={r} spin={false} />
        <path d={`M${cx - 40},${cy - r + 10} L${cx},${cy - r - 50} L${cx + 40},${cy - r + 10} Z`} fill="#8B5A3C" stroke={C.out} strokeWidth={SW} />
        <Actor x={cx - 18} y={cy - r - 44} s={0.16} action="throw" />
        {shots.map((reach, i) => {
          if (ph === 0 && i === 2) return null;
          const st = ph === 1 ? 0 : i * per;
          const prog = ph === 1 ? Math.min(1, p * 1.2) : interpolate(p, [st, st + per * 0.95], [0, 1], clamp);
          if (prog <= 0 && ph === 0) return null;
          const R = r + 50;
          const pts: string[] = [];
          const steps = 40;
          for (let s = 0; s <= steps * prog; s++) {
            const th = (s / steps) * reach;
            const rr = i === 2 || ph === 1 ? R : R - (r * 0 + 50) * Math.pow(s / steps, 2);
            pts.push(`${cx + rr * Math.sin(th)},${cy - rr * Math.cos(th)}`);
          }
          const last = pts[pts.length - 1]?.split(",").map(Number) ?? [cx, cy - R];
          return (
            <g key={i}>
              <polyline points={pts.join(" ")} fill="none" stroke={["#FF4D4D", "#FFD400", "#3DFF8A"][i]} strokeWidth={5} strokeDasharray="10 8" />
              <circle cx={last[0]} cy={last[1]} r={13} fill={["#FF4D4D", "#FFD400", "#3DFF8A"][i]} stroke={C.out} strokeWidth={3} />
            </g>
          );
        })}
        {ph === 1 ? <Tag x={cx} y={120} text="GIRTI RAHEGI… CHHUEGI NAHI" size={34} color="#3DFF8A" /> : null}
      </>
    );
  }

  if (k === "throw") {
    // larka gend seedhi phenkta hai, gend thodi door ja kar gir jaati hai
    const t = interpolate(p, [0.18, 0.75], [0, 1], clamp);
    const bx = 330 + t * 620;
    const by = 470 - (Math.sin(t * Math.PI) * 120 - t * 140) + (t > 0 ? 0 : 0);
    const landed = t >= 1;
    body = (
      <>
        <rect x={-50} y={-50} width={1400} height={820} fill="#9FD3F0" />
        {[0, 1, 2].map((i) => (
          <ellipse key={i} cx={200 + i * 420 + f * 0.4} cy={110 + i * 20} rx={80} ry={24} fill="white" />
        ))}
        <path d="M-50,600 Q300,570 640,600 T1350,590 L1350,800 L-50,800 Z" fill={C.green} stroke={C.out} strokeWidth={SW} />
        <Actor x={260} y={630} s={0.62} action={p < 0.2 ? "throw" : "point"} delay={22} />
        {t > 0 ? (
          <>
            <path
              d={`M330,470 Q${330 + 310},${470 - 240} ${bx},${by}`}
              fill="none"
              stroke="white"
              strokeDasharray="10 10"
              strokeWidth={4}
              opacity={0.7}
            />
            <circle cx={bx} cy={landed ? 605 : by} r={18} fill="#FF4D4D" stroke={C.out} strokeWidth={4} />
            {landed ? <Tag x={bx} y={540} text="GIR GAYI" size={30} /> : null}
          </>
        ) : null}
      </>
    );
  }

  if (k === "laser") {
    // zameen se laser chaand ke aaine par, roshni wapas
    const sx = 260;
    const sy = 560;
    const ex = 980;
    const ey = 170;
    const cyc = (f % 36) / 36;
    const go = cyc < 0.5;
    const q = go ? cyc * 2 : (cyc - 0.5) * 2;
    const px = go ? sx + (ex - sx) * q : ex + (sx - ex) * q;
    const py = go ? sy + (ey - sy) * q : ey + (sy - ey) * q;
    body = (
      <>
        <Stars />
        <Earth x={180} y={760} r={330} />
        <Moon x={1040} y={130} r={110} />
        <rect x={985} y={150} width={46} height={30} fill="#B9B4A8" stroke={C.out} strokeWidth={3} />
        {[0, 1, 2].map((i) => (
          <rect key={i} x={990 + i * 13} y={155} width={10} height={20} fill="#BFE6FF" stroke={C.out} strokeWidth={1.5} />
        ))}
        <line x1={sx} y1={sy} x2={ex} y2={ey} stroke="#3DFF8A" strokeWidth={3} opacity={0.35} />
        <circle cx={px} cy={py} r={12} fill={go ? "#3DFF8A" : "#FFD400"} stroke="white" strokeWidth={3} />
        <g transform={`translate(${sx},${sy}) rotate(-28)`}>
          <rect x={-60} y={-24} width={120} height={48} rx={8} fill="#E6E6E6" stroke={C.out} strokeWidth={4} />
        </g>
        <Tag x={640} y={420} text={`${go ? "JAATI" : "WAPAS AATI"} ROSHNI`} size={30} color={go ? "#3DFF8A" : "#FFD400"} />
      </>
    );
  }

  if (k === "seesaw") {
    // jhoola: ek taraf bhaari aadmi, doosri taraf halka bachcha, balance point bhaari ki taraf
    const tilt = -10 + Math.sin(f / 12) * 2;
    const px = 520;
    const py = 560;
    const L = 360;
    const rad = (tilt * Math.PI) / 180;
    const lx = px - (L - 120) * Math.cos(rad);
    const ly = py - (L - 120) * Math.sin(rad) * -1;
    const rx = px + (L + 120) * Math.cos(rad);
    const ry = py + (L + 120) * Math.sin(rad);
    body = (
      <>
        <rect x={-50} y={-50} width={1400} height={820} fill="#BFE3F2" />
        <path d="M-50,640 Q400,610 800,640 T1350,630 L1350,800 L-50,800 Z" fill={C.green} stroke={C.out} strokeWidth={SW} />
        <line x1={px - (L - 120) * Math.cos(rad)} y1={py + (L - 120) * Math.sin(rad) * -1} x2={rx} y2={ry} stroke={C.out} strokeWidth={30} strokeLinecap="round" />
        <line x1={px - (L - 120) * Math.cos(rad)} y1={py + (L - 120) * Math.sin(rad) * -1} x2={rx} y2={ry} stroke="#C46A2B" strokeWidth={22} strokeLinecap="round" />
        <path d={`M${px},${py} L${px - 40},640 L${px + 40},640 Z`} fill="#7A2632" stroke={C.out} strokeWidth={SW} />
        <circle cx={px} cy={py} r={12} fill="#FFD400" stroke={C.out} strokeWidth={3} />
        <Actor x={lx + 10} y={ly - 10 + 70 * 0.95} s={0.95} action="sit" outfit="kurta" beard facing={1} />
        <Actor x={rx - 20} y={ry - 10 + 70 * 0.5} s={0.5} action="sit" expr="happy" facing={-1} shirt="#3B7FC4" />
        <Tag x={px} y={py + 130} text="BALANCE POINT" size={28} color="#FFD400" />
        <Tag x={lx + 10} y={ly - 340} text="BHAARI" size={30} />
        <Tag x={rx - 20} y={ry - 200} text="HALKA" size={30} />
              </>
    );
  }

  if (k === "tug") {
    // rassa-kashi: ZAMEEN vs CHAAND, beech mein 1 kg paani; zameen jeet jaati hai
    const sh = Math.min(1, p * 1.4) * 140;
    body = (
      <>
        <rect x={-50} y={-50} width={1400} height={820} fill="#2A2350" />
        {[...Array(40)].map((_, i) => (
          <circle key={i} cx={random(`tx${i}`) * 1280} cy={random(`ty${i}`) * 300} r={1.6} fill="white" opacity={0.6} />
        ))}
        <rect x={-50} y={600} width={1400} height={200} fill="#5B4A3A" stroke={C.out} strokeWidth={4} />
        <line x1={260} y1={430} x2={1020} y2={430} stroke={C.out} strokeWidth={14} transform={`translate(${-sh},0)`} />
        <line x1={260} y1={430} x2={1020} y2={430} stroke="#D9B98A" strokeWidth={8} transform={`translate(${-sh},0)`} />
        <g transform={`translate(${640 - sh},430)`}>
          <path d="M-40,-10 L40,-10 L32,70 L-32,70 Z" fill="#4E9AD6" stroke={C.out} strokeWidth={4} />
          <Tag x={0} y={110} text="1 KG PAANI" size={24} />
        </g>
        <Actor x={240 - sh * 0.3} y={640} s={0.75} action="pull" facing={1} shirt="#3B7FC4" />
        <Actor x={1040 - sh} y={640} s={0.62} action="pull" facing={-1} shirt="#9AA3AF" expr="shock" />
        <Earth x={180 - sh * 0.3} y={150} r={70} />
        <Moon x={1060 - sh} y={170} r={50} />
        <Tag x={200} y={270} text="ZAMEEN" size={34} color="#4DD0FF" />
        <Tag x={1060 - sh} y={270} text="CHAAND" size={34} color="#E7E2D3" />
        {p > 0.65 ? <Tag x={640} y={200} text="ZAMEEN JEET GAYI ✓" size={44} color="#3DFF8A" /> : null}
      </>
    );
  }

  if (k === "ant") {
    // chyunti ki chaal: chaand bohat dheere neeche aata hai
    const ax = 150 + p * 260;
    const legs = Math.sin(f * 0.8) * 6;
    body = (
      <>
        <rect x={-50} y={-50} width={1400} height={820} fill="#16213E" />
        {[...Array(50)].map((_, i) => (
          <circle key={i} cx={random(`zx${i}`) * 1280} cy={random(`zy${i}`) * 400} r={1.8} fill="white" opacity={0.6} />
        ))}
        <Moon x={900} y={120 + p * 25} r={80} />
        <Arrow x1={900} y1={230 + p * 25} x2={900} y2={290 + p * 25} color="#FFD400" />
        <rect x={-50} y={560} width={1400} height={240} fill="#7A5A3A" stroke={C.out} strokeWidth={4} />
        <g transform={`translate(${ax},540) scale(2.2)`} stroke={C.out} strokeWidth={2}>
          {[-14, 0, 14].map((lx, i) => (
            <g key={i}>
              <line x1={lx} y1={0} x2={lx - 8 + (i % 2 ? legs : -legs)} y2={16} />
              <line x1={lx} y1={0} x2={lx + 8 + (i % 2 ? -legs : legs)} y2={16} />
            </g>
          ))}
          <ellipse cx={-22} cy={-2} rx={14} ry={10} fill="#2A1A12" />
          <ellipse cx={0} cy={0} rx={10} ry={8} fill="#2A1A12" />
          <circle cx={18} cy={-4} r={9} fill="#2A1A12" />
          <path d="M22,-12 q10,-14 18,-10 M18,-12 q4,-16 12,-16" fill="none" />
        </g>
        <Tag x={640} y={480} text="DHEERE… DHEERE…" size={36} color="#FFD400" />
      </>
    );
  }

  if (k === "volcano") {
    const sh = Math.sin(f * 2.2) * 5;
    body = (
      <g transform={`translate(${sh},${Math.cos(f * 2.9) * 3})`}>
        <rect x={-50} y={-50} width={1400} height={820} fill="#3A2430" />
        <Moon x={1050} y={150} r={150} />
        <path d="M380,620 L620,250 L700,250 L940,620 Z" fill="#6B4A2E" stroke={C.out} strokeWidth={SW} />
        <path d="M620,250 L700,250 L680,300 L640,300 Z" fill="#FF6A2B" stroke={C.out} strokeWidth={3} />
        {[...Array(14)].map((_, i) => {
          const t = ((f * 1.5 + i * 9) % 60) / 60;
          return <circle key={i} cx={660 + (random(`vx${i}`) - 0.5) * 300 * t} cy={250 - Math.sin(t * Math.PI) * 220} r={10 + random(`vr${i}`) * 12} fill={i % 2 ? "#FF6A2B" : "#FFB020"} stroke={C.out} strokeWidth={2} opacity={1 - t * 0.6} />;
        })}
        <rect x={-50} y={600} width={1400} height={200} fill="#4A3020" stroke={C.out} strokeWidth={4} />
        <path d="M100,640 L180,660 L150,700 L240,720 M1000,630 L1080,670 L1050,700" stroke={C.out} strokeWidth={5} fill="none" />
        <Actor x={210} y={650} s={0.5} action="run" facing={-1} expr="shock" delay={0} />
      </g>
    );
  }

  if (k === "tide" || k === "seasky") {
    // samandar: chaand paani kheenchta hai; seasky = film jaisa paani aasmaan ki taraf (NAHI)
    const lvl = k === "tide" ? 470 + Math.sin(f / 14) * 45 : 500;
    const col = k === "seasky" ? interpolate(p, [0, 0.7], [0, 360], clamp) : 0;
    body = (
      <>
        <rect x={-50} y={-50} width={1400} height={820} fill={k === "seasky" ? "#2A2350" : "#F6C98E"} />
        <Moon x={k === "seasky" ? 980 : 760} y={k === "seasky" ? 190 : 110} r={k === "seasky" ? 115 : 70} />
        {k === "tide" ? <Arrow x1={760} y1={200} x2={760} y2={300} color="#FFD400" label="KHEENCH" /> : null}
        {[...Array(6)].map((_, i) => (
          <rect key={i} x={40 + i * 90} y={330 + (i % 3) * 30} width={80} height={300} fill={["#C9A57A", "#B88E62", "#D9B98A"][i % 3]} stroke={C.out} strokeWidth={4} />
        ))}
        {k === "seasky" ? (
          <path d={`M640,${520} Q700,${520 - col} 760,${560 - col * 0.2} Q860,${520 - col} 920,520 Z`} fill="#2F7FC1" stroke={C.out} strokeWidth={4} opacity={0.9} />
        ) : null}
        <path d={`M-50,${lvl} ${[...Array(15)].map((_, i) => `Q${i * 100 + 50},${lvl - 12 + Math.sin(f / 6 + i) * 10} ${i * 100 + 100},${lvl}`).join(" ")} L1400,800 L-50,800 Z`} fill="#2F7FC1" stroke={C.out} strokeWidth={4} opacity={0.92} />
        {k === "tide" ? (
          <>
            <line x1={1150} y1={380} x2={1150} y2={600} stroke="white" strokeWidth={4} />
            {[0, 1, 2, 3, 4].map((i) => (
              <line key={i} x1={1140} x2={1160} y1={400 + i * 45} y2={400 + i * 45} stroke="white" strokeWidth={3} />
            ))}
            <Arrow x1={1100} y1={lvl + 10} x2={1100} y2={lvl - 50} color={Math.cos(f / 14) > 0 ? "#3DFF8A" : "#FF4D4D"} />
          </>
        ) : null}
        {k === "seasky" ? <Tag x={430} y={250} text={spec.text ?? "FILM MEIN…"} size={40} color="#FFD400" /> : null}
      </>
    );
  }

  return (
    <AbsoluteFill style={{ background: "#0B1430" }}>
      <AbsoluteFill style={{ transform: `scale(${1 + p * 0.05})`, transformOrigin: "50% 50%" }}>
        <Svg>{body}</Svg>
      </AbsoluteFill>
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at center, rgba(0,0,0,0) 62%, rgba(0,0,0,0.38) 100%)" }} />
      <Grain opacity={0.05} />
      {spec.label ? <Label text={spec.label} color={spec.labelColor ?? "#1D4ED8"} /> : null}
    </AbsoluteFill>
  );
};
