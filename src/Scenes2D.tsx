import React from "react";
import { AbsoluteFill, interpolate, random, spring, useCurrentFrame, useVideoConfig } from "remotion";

// Desi 2D storybook style (analysis/2d-style-guide.webp): saaf outline, soft shading, qudrati rang.
export const C = {
  out: "#2A1A12",
  skin: "#C98B5E",
  skinSh: "#A86E45",
  hair: "#1E1410",
  shirt: "#D7362B",
  shirtSh: "#A82820",
  wall: "#E9CFA5",
  wallSh: "#D9B98A",
  floor: "#8B5A3C",
  blue: "#3B7FC4",
  green: "#5FA64A",
  mustard: "#E3A72F",
  maroon: "#7A2632",
  cream: "#FFF3DC",
};
const SW = 4; // outline width

const ease = (x: number) => 1 - Math.pow(1 - Math.min(1, Math.max(0, x)), 3);

// ---------- Character ----------
export type Expr = "neutral" | "happy" | "shock" | "curious";
export const Boy: React.FC<{
  x: number;
  y: number;
  s?: number;
  expr?: Expr;
  look?: number; // -1..1 pupils
  arms?: "down" | "laptop" | "none";
  glow?: string; // screen glow colour on face
}> = ({ x, y, s = 1, expr = "neutral", look = 0, arms = "down", glow }) => {
  const f = useCurrentFrame();
  const breathe = Math.sin(f / 9) * 2;
  const blink = f % 70 > 66 ? 1 : f % 70 > 64 ? 0.4 : 0; // 0 open .. 1 closed
  const tilt = Math.sin(f / 23) * 2.5;
  const eyeRy = 13 * (1 - blink) + 1;
  const brow = expr === "shock" ? -10 : expr === "curious" ? -4 : 0;
  return (
    <g transform={`translate(${x},${y + breathe}) scale(${s})`} stroke={C.out} strokeWidth={SW} strokeLinejoin="round" strokeLinecap="round">
      {/* torso */}
      <path d="M-62,-92 Q0,-108 62,-92 L74,60 L-74,60 Z" fill={C.shirt} />
      <path d="M20,-98 Q55,-95 62,-92 L74,60 L34,60 Z" fill={C.shirtSh} stroke="none" />
      <path d="M-62,-92 Q0,-108 62,-92 L74,60 L-74,60 Z" fill="none" />
      <path d="M-18,-100 Q0,-82 18,-100" fill="none" />
      {arms === "down" ? (
        <>
          <path d="M-62,-88 Q-92,-30 -84,40" fill="none" strokeWidth={30} stroke={C.out} />
          <path d="M-62,-88 Q-92,-30 -84,40" fill="none" strokeWidth={22} stroke={C.shirt} />
          <path d="M62,-88 Q92,-30 84,40" fill="none" strokeWidth={30} stroke={C.out} />
          <path d="M62,-88 Q92,-30 84,40" fill="none" strokeWidth={22} stroke={C.shirtSh} />
        </>
      ) : null}
      {arms === "laptop" ? (
        <>
          <path d="M-62,-86 Q-90,-20 -40,20" fill="none" strokeWidth={30} stroke={C.out} />
          <path d="M-62,-86 Q-90,-20 -40,20" fill="none" strokeWidth={22} stroke={C.shirt} />
          <path d="M62,-86 Q90,-20 40,20" fill="none" strokeWidth={30} stroke={C.out} />
          <path d="M62,-86 Q90,-20 40,20" fill="none" strokeWidth={22} stroke={C.shirtSh} />
        </>
      ) : null}
      <g transform={`rotate(${tilt},0,-110)`}>
        {/* neck */}
        <rect x={-14} y={-112} width={28} height={24} fill={C.skinSh} />
        {/* ears */}
        <ellipse cx={-53} cy={-158} rx={10} ry={14} fill={C.skin} />
        <ellipse cx={53} cy={-158} rx={10} ry={14} fill={C.skin} />
        {/* head */}
        <ellipse cx={0} cy={-160} rx={52} ry={58} fill={C.skin} />
        <path d="M18,-214 Q55,-190 50,-140 Q45,-112 10,-102 Q40,-130 18,-214Z" fill={C.skinSh} stroke="none" opacity={0.55} />
        {glow ? <ellipse cx={0} cy={-150} rx={50} ry={52} fill={glow} stroke="none" opacity={0.22} /> : null}
        {/* hair */}
        <path d="M-57,-160 Q-66,-226 0,-224 Q62,-228 57,-160 Q50,-196 18,-192 Q-6,-206 -30,-190 Q-46,-186 -57,-160Z" fill={C.hair} />
        {/* brows */}
        <path d={`M-32,${-182 + brow} Q-20,${-190 + brow} -8,${-182 + brow}`} fill="none" strokeWidth={5} />
        <path d={`M8,${-182 + brow} Q20,${-190 + brow} 32,${-182 + brow}`} fill="none" strokeWidth={5} />
        {/* eyes */}
        <ellipse cx={-20} cy={-160} rx={11} ry={eyeRy} fill="white" strokeWidth={3} />
        <ellipse cx={20} cy={-160} rx={11} ry={eyeRy} fill="white" strokeWidth={3} />
        {blink < 0.9 ? (
          <>
            <circle cx={-20 + look * 4} cy={-158} r={expr === "shock" ? 4 : 6} fill={C.out} stroke="none" />
            <circle cx={20 + look * 4} cy={-158} r={expr === "shock" ? 4 : 6} fill={C.out} stroke="none" />
          </>
        ) : null}
        {/* nose */}
        <path d="M0,-150 Q-6,-136 2,-134" fill="none" strokeWidth={3} />
        {/* cheeks */}
        <ellipse cx={-32} cy={-136} rx={9} ry={5} fill="#E07A6A" stroke="none" opacity={0.5} />
        <ellipse cx={32} cy={-136} rx={9} ry={5} fill="#E07A6A" stroke="none" opacity={0.5} />
        {/* mouth */}
        {expr === "happy" ? (
          <path d="M-18,-124 Q0,-100 18,-124 Z" fill="#8E2A2A" strokeWidth={3} />
        ) : expr === "shock" ? (
          <ellipse cx={0} cy={-118} rx={9} ry={12} fill="#8E2A2A" strokeWidth={3} />
        ) : (
          <path d="M-12,-122 Q0,-114 12,-122" fill="none" strokeWidth={3} />
        )}
      </g>
    </g>
  );
};

// ---------- Shared bits ----------
export const Label: React.FC<{ text: string; delay?: number; color?: string }> = ({ text, delay = 4, color = "#1D4ED8" }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const sp = spring({ frame: f - delay, fps, config: { damping: 12, stiffness: 170 } });
  return (
    <div
      style={{
        position: "absolute",
        top: "7%",
        left: "50%",
        transform: `translateX(-50%) scale(${0.6 + sp * 0.4})`,
        opacity: sp,
        background: color,
        color: "white",
        fontFamily: "Arial Black, Arial, sans-serif",
        fontSize: 40,
        padding: "8px 24px",
        borderRadius: 8,
        border: `4px solid ${C.out}`,
        boxShadow: "0 8px 0 rgba(0,0,0,0.35)",
        whiteSpace: "nowrap",
        letterSpacing: 1,
      }}
    >
      {text}
    </div>
  );
};

const Cam: React.FC<{ children: React.ReactNode; from?: number; to?: number; panX?: number; origin?: string }> = ({
  children,
  from = 1,
  to = 1.1,
  panX = 0,
  origin = "50% 50%",
}) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const p = f / Math.max(1, durationInFrames);
  return (
    <AbsoluteFill style={{ transform: `translateX(${panX * p}px) scale(${from + (to - from) * p})`, transformOrigin: origin }}>
      {children}
    </AbsoluteFill>
  );
};

const Svg: React.FC<{ children: React.ReactNode }> = ({ children }) => (
  <svg viewBox="0 0 1280 720" width="100%" height="100%" style={{ position: "absolute", inset: 0 }}>
    {children}
  </svg>
);

const Room: React.FC<{ dim?: number }> = ({ dim = 0 }) => {
  const f = useCurrentFrame();
  return (
    <g stroke={C.out} strokeWidth={SW} strokeLinejoin="round">
      <rect x={-200} y={0} width={1680} height={560} fill={C.wall} stroke="none" />
      <rect x={-200} y={0} width={240} height={560} fill={C.wallSh} stroke="none" />
      <rect x={-200} y={540} width={1680} height={200} fill={C.floor} />
      {/* window, night */}
      <rect x={150} y={110} width={260} height={220} fill="#1E3A5F" />
      <circle cx={340} cy={170} r={30} fill="#FFF1C1" />
      {[0, 1, 2, 3, 4].map((i) => (
        <circle key={i} cx={180 + i * 45} cy={150 + (i % 2) * 70} r={3} fill="white" stroke="none" opacity={0.5 + 0.5 * Math.sin(f / 5 + i)} />
      ))}
      <line x1={280} y1={110} x2={280} y2={330} />
      <path d={`M130,96 Q${170 + Math.sin(f / 10) * 6},220 150,345 L120,345 L120,96Z`} fill={C.maroon} />
      <path d={`M430,96 Q${390 + Math.sin(f / 10) * 6},220 410,345 L440,345 L440,96Z`} fill={C.maroon} />
      {/* poster */}
      <rect x={560} y={120} width={150} height={190} fill={C.mustard} transform="rotate(-3,635,215)" />
      <circle cx={635} cy={200} r={40} fill={C.blue} transform="rotate(-3,635,215)" />
      <path d="M605,265 L665,265" transform="rotate(-3,635,215)" />
      {/* lamp */}
      <rect x={1040} y={360} width={20} height={160} fill="#6B4A2E" />
      <path d="M990,360 L1110,360 L1080,280 L1020,280Z" fill={C.mustard} />
      <ellipse cx={1050} cy={420} rx={160} ry={120} fill="#FFE29A" stroke="none" opacity={0.25 + 0.05 * Math.sin(f / 4)} />
      <rect x={990} y={515} width={130} height={30} fill="#6B4A2E" />
      {/* bed */}
      <rect x={720} y={430} width={520} height={130} fill="#2F5D8C" />
      <rect x={720} y={400} width={140} height={50} rx={20} fill={C.cream} />
      <rect x={700} y={360} width={30} height={220} fill="#6B4A2E" />
      {dim ? <rect x={-200} y={0} width={1680} height={740} fill="#0A1024" stroke="none" opacity={dim} /> : null}
    </g>
  );
};

// ---------- Scenes ----------
// S1: screen par video dekh raha hai
export const SceneScreen: React.FC = () => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const prog = f / durationInFrames;
  return (
    <AbsoluteFill style={{ background: "#16213A" }}>
      <Cam from={1.0} to={1.08} origin="50% 40%">
        <Svg>
          <rect x={0} y={0} width={1280} height={720} fill="#1C2B4A" />
          <ellipse cx={640} cy={380} rx={420} ry={260} fill="#4FA3FF" opacity={0.18 + 0.05 * Math.sin(f / 3)} />
          <Boy x={640} y={560} s={1.45} expr="curious" look={0} arms="laptop" glow="#7CC4FF" />
          {/* desk + laptop back */}
          <rect x={200} y={600} width={880} height={140} fill="#6B4A2E" stroke={C.out} strokeWidth={SW} />
          <path d="M470,610 L810,610 L790,430 L490,430 Z" fill="#B9BEC8" stroke={C.out} strokeWidth={SW} strokeLinejoin="round" />
          <circle cx={640} cy={520} r={16} fill="#D9DDE5" stroke={C.out} strokeWidth={3} />
        </Svg>
      </Cam>
      {/* floating video player card */}
      <div
        style={{
          position: "absolute",
          right: 70,
          top: 150,
          width: 330,
          transform: `translateY(${(1 - ease(f / 8)) * 60}px) rotate(3deg)`,
          opacity: ease(f / 8),
          background: "#111",
          border: `4px solid ${C.out}`,
          borderRadius: 14,
          overflow: "hidden",
          boxShadow: "0 12px 0 rgba(0,0,0,0.35)",
        }}
      >
        <div style={{ height: 170, background: "linear-gradient(135deg,#3B7FC4,#7A2632)", display: "flex", alignItems: "center", justifyContent: "center" }}>
          <div style={{ width: 0, height: 0, borderLeft: "44px solid white", borderTop: "28px solid transparent", borderBottom: "28px solid transparent" }} />
        </div>
        <div style={{ height: 10, background: "#444" }}>
          <div style={{ width: `${10 + prog * 80}%`, height: "100%", background: "#FF2D2D" }} />
        </div>
      </div>
      <Label text="TUM, ABHI, YAHAN" />
    </AbsoluteFill>
  );
};

// S2: kamra
export const SceneRoom: React.FC = () => (
  <AbsoluteFill>
    <Cam from={1.12} to={1.0} panX={-60}>
      <Svg>
        <Room />
        <Boy x={950} y={520} s={1.1} expr="neutral" look={-1} />
      </Svg>
    </Cam>
    <Label text="TUMHARA KAMRA" />
  </AbsoluteFill>
);

// S3: aas paas ki awaazein
const SoundIcon: React.FC<{ x: number; y: number; d: number; kind: "car" | "bird" | "fan" | "dog" }> = ({ x, y, d, kind }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const sp = spring({ frame: f - d, fps, config: { damping: 10, stiffness: 160 } });
  const bob = Math.sin((f + d * 7) / 6) * 6;
  const icon =
    kind === "car" ? (
      <g>
        <rect x={-46} y={-10} width={92} height={30} rx={8} fill={C.shirt} />
        <path d="M-28,-10 L-16,-32 L20,-32 L32,-10Z" fill={C.cream} />
        <circle cx={-26} cy={22} r={10} fill={C.out} />
        <circle cx={26} cy={22} r={10} fill={C.out} />
      </g>
    ) : kind === "bird" ? (
      <g>
        <ellipse cx={0} cy={0} rx={30} ry={22} fill={C.mustard} />
        <circle cx={22} cy={-14} r={14} fill={C.mustard} />
        <path d="M34,-14 L48,-10 L34,-6Z" fill="#E36A2F" />
        <path d={`M-10,-6 Q-30,${-30 + Math.sin(f / 2) * 14} -40,-6`} fill={C.mustard} />
        <circle cx={25} cy={-17} r={3} fill={C.out} />
      </g>
    ) : kind === "fan" ? (
      <g transform={`rotate(${f * 25})`}>
        {[0, 120, 240].map((a) => (
          <ellipse key={a} cx={0} cy={-28} rx={12} ry={28} fill={C.blue} transform={`rotate(${a})`} />
        ))}
        <circle r={10} fill={C.cream} />
      </g>
    ) : (
      <g>
        <ellipse cx={0} cy={6} rx={34} ry={20} fill="#9C6B43" />
        <circle cx={30} cy={-14} r={18} fill="#9C6B43" />
        <ellipse cx={22} cy={-28} rx={7} ry={14} fill="#6B4A2E" />
        <circle cx={36} cy={-16} r={3} fill={C.out} />
      </g>
    );
  return (
    <g transform={`translate(${x},${y + bob}) scale(${sp})`} stroke={C.out} strokeWidth={SW} strokeLinejoin="round">
      <circle r={70} fill="white" />
      {icon}
      {[0, 1, 2].map((i) => {
        const r = 80 + (((f - d) * 3 + i * 25) % 75);
        return <circle key={i} r={r} fill="none" stroke="white" strokeWidth={4} opacity={Math.max(0, 1 - (r - 80) / 75)} />;
      })}
    </g>
  );
};
export const SceneSounds: React.FC = () => (
  <AbsoluteFill>
    <Cam from={1.0} to={1.06}>
      <Svg>
        <Room dim={0.45} />
        <Boy x={640} y={600} s={1.25} expr="curious" look={1} />
        <SoundIcon x={230} y={300} d={2} kind="car" />
        <SoundIcon x={1050} y={260} d={6} kind="bird" />
        <SoundIcon x={330} y={520} d={10} kind="fan" />
        <SoundIcon x={980} y={500} d={14} kind="dog" />
      </Svg>
    </Cam>
    <Label text="AAS PAAS KI AWAAZEIN" color="#7A2632" />
  </AbsoluteFill>
);

// S4: haath mein phone
export const ScenePhone: React.FC = () => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const bubbles = ["Kahan ho?", "Video dekh raha hoon", "😄👍"];
  return (
    <AbsoluteFill style={{ background: "radial-gradient(circle at 50% 45%, #F2C879, #C9762E)" }}>
      <Cam from={1.0} to={1.1}>
        <Svg>
          {[...Array(14)].map((_, i) => (
            <line key={i} x1={640} y1={330} x2={640 + Math.cos(i * 0.45 + f / 40) * 900} y2={330 + Math.sin(i * 0.45 + f / 40) * 900} stroke="#FFE3A8" strokeWidth={30} opacity={0.35} />
          ))}
          <g transform={`translate(640,${380 + Math.sin(f / 8) * 6}) rotate(${-6 + Math.sin(f / 14) * 2})`} stroke={C.out} strokeWidth={SW} strokeLinejoin="round">
            {/* phone */}
            <rect x={-120} y={-230} width={240} height={440} rx={34} fill="#1D1D24" />
            <rect x={-104} y={-204} width={208} height={392} rx={18} fill="#EAF2FF" />
            {/* hand */}
            <path d="M-150,40 Q-170,140 -120,330 L130,330 Q150,200 150,60 Q140,20 118,40 L118,150 L-120,150 Q-130,60 -150,40Z" fill={C.skin} />
            <path d="M-120,150 Q-60,120 -40,160 M118,90 Q150,80 150,60" fill="none" />
            <ellipse cx={-128} cy={30} rx={24} ry={40} fill={C.skin} transform="rotate(-15,-128,30)" />
            <rect x={-150} y={250} width={300} height={100} fill={C.shirt} />
          </g>
        </Svg>
      </Cam>
      {bubbles.map((b, i) => {
        const sp = spring({ frame: f - 3 - i * 7, fps, config: { damping: 11, stiffness: 200 } });
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: i === 1 ? 560 : 540,
              top: 200 + i * 62,
              transform: `scale(${sp})`,
              transformOrigin: "left center",
              background: i === 1 ? "#2F7DF6" : "white",
              color: i === 1 ? "white" : "#222",
              border: `3px solid ${C.out}`,
              borderRadius: 16,
              padding: "6px 14px",
              fontFamily: "Arial, sans-serif",
              fontWeight: 700,
              fontSize: 22,
            }}
          >
            {b}
          </div>
        );
      })}
      <Label text="HAATH MEIN PHONE" />
    </AbsoluteFill>
  );
};

// S5: poora yaqeen — haqeeqat (end par cracks)
export const SceneReal: React.FC = () => {
  const f = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const stamp = spring({ frame: f - 8, fps, config: { damping: 9, stiffness: 220 } });
  const crack = interpolate(f, [durationInFrames - 22, durationInFrames - 4], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <AbsoluteFill style={{ background: "#9BD27A" }}>
      <Cam from={1.0} to={1.08}>
        <Svg>
          <rect width={1280} height={720} fill="#A6D98A" />
          {[...Array(10)].map((_, i) => (
            <circle key={i} cx={100 + i * 130} cy={120 + (i % 3) * 40} r={18 + (i % 4) * 6} fill="white" opacity={0.35} />
          ))}
          <path d="M0,560 Q320,500 640,560 T1280,560 L1280,720 L0,720Z" fill="#5FA64A" stroke={C.out} strokeWidth={SW} />
          <Boy x={400} y={600} s={1.4} expr="happy" look={1} />
        </Svg>
      </Cam>
      <div
        style={{
          position: "absolute",
          right: 120,
          top: 210,
          transform: `rotate(-10deg) scale(${2.2 - stamp * 1.2})`,
          opacity: Math.min(1, stamp * 1.5),
          border: "8px solid #1E8A3C",
          color: "#1E8A3C",
          background: "rgba(255,255,255,0.85)",
          borderRadius: 18,
          padding: "14px 28px",
          fontFamily: "Arial Black, Arial, sans-serif",
          fontSize: 64,
          textAlign: "center",
          lineHeight: 1,
        }}
      >
        100%
        <br />
        HAQEEQAT ✔
      </div>
      {crack > 0 ? (
        <Svg>
          <g stroke="white" strokeWidth={5} fill="none" opacity={crack} strokeDasharray="1400" strokeDashoffset={1400 * (1 - crack)}>
            <path d="M640,0 L600,140 L690,230 L620,380 L700,520 L650,720" />
            <path d="M690,230 L860,260 L980,200 M620,380 L420,420 L300,360" />
          </g>
        </Svg>
      ) : null}
      <Label text="POORA YAQEEN?" color="#1E8A3C" />
    </AbsoluteFill>
  );
};

// S7: kamre se zoom out -> poori duniya
export const SceneWorld: React.FC = () => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const p = ease(f / (durationInFrames * 0.7));
  return (
    <AbsoluteFill style={{ background: "#0B1430" }}>
      <Svg>
        {[...Array(60)].map((_, i) => (
          <circle key={i} cx={random(`sx${i}`) * 1280} cy={random(`sy${i}`) * 720} r={random(`sr${i}`) * 2.5 + 0.5} fill="white" opacity={0.4 + 0.6 * Math.abs(Math.sin(f / 6 + i))} />
        ))}
        <defs>
          <clipPath id="earthClip">
            <circle cx={640} cy={330} r={230} />
          </clipPath>
        </defs>
        <g transform={`translate(640,330) scale(${0.35 + p * 0.65}) translate(-640,-330)`}>
          <circle cx={640} cy={330} r={250} fill="#4FA3FF" opacity={0.18} />
          <g clipPath="url(#earthClip)">
            <rect x={400} y={90} width={480} height={480} fill={C.blue} />
            <g transform={`translate(${-((f * 4) % 960)},0)`}>
              {[0, 960].map((o) => (
                <g key={o} fill={C.green} stroke={C.out} strokeWidth={4}>
                  <path d={`M${450 + o},200 q60,-60 130,-10 q40,40 -10,90 q-60,40 -110,10 q-40,-40 -10,-90z`} />
                  <path d={`M${700 + o},330 q80,-30 120,40 q20,80 -60,100 q-70,0 -70,-60 q-10,-50 10,-80z`} />
                  <path d={`M${1000 + o},180 q90,-20 140,30 q20,50 -40,60 q-80,10 -100,-30z`} />
                  <path d={`M${1200 + o},380 q60,-20 90,30 q0,60 -60,60 q-50,-20 -30,-90z`} />
                </g>
              ))}
            </g>
            <circle cx={720} cy={420} r={230} fill="#0B1430" opacity={0.28} />
          </g>
          <circle cx={640} cy={330} r={230} fill="none" stroke={C.out} strokeWidth={6} />
        </g>
      </Svg>
      <Label text="TUMHARI POORI DUNIYA" color="#2F5D8C" />
    </AbsoluteFill>
  );
};

// S8: duniya ek computer ke andar — SIMULATION?
export const SceneSimulation: React.FC = () => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const zoom = interpolate(f, [0, 30], [2.4, 1], { extrapolateRight: "clamp", easing: (x) => 1 - Math.pow(1 - x, 3) });
  const t = spring({ frame: f - 24, fps, config: { damping: 10, stiffness: 180 } });
  const shake = f > 52 && f < 64 ? (random(`k${f}`) - 0.5) * 18 : 0;
  return (
    <AbsoluteFill style={{ background: "#120E1C", transform: `translate(${shake}px,${shake * 0.6}px)` }}>
      <AbsoluteFill style={{ transform: `scale(${zoom})`, transformOrigin: "50% 42%" }}>
        <Svg>
          {/* code rain */}
          {[...Array(26)].map((_, i) => (
            <text key={i} x={20 + i * 50} y={((f * (6 + (i % 5) * 2) + i * 90) % 900) - 100} fill="#3DFF8A" opacity={0.25} fontFamily="monospace" fontSize={22} style={{ writingMode: "vertical-rl" }}>
              {"10110100101101"}
            </text>
          ))}
          <g stroke={C.out} strokeWidth={SW} strokeLinejoin="round">
            <rect x={330} y={70} width={620} height={450} rx={30} fill="#D8CDB8" />
            <rect x={370} y={105} width={540} height={360} rx={16} fill="#06140C" />
            <rect x={560} y={520} width={160} height={50} fill="#BFB39C" />
            <rect x={470} y={565} width={340} height={30} rx={8} fill="#D8CDB8" />
            <circle cx={880} cy={492} r={9} fill={f % 12 < 6 ? "#3DFF8A" : "#14532D"} />
          </g>
          {/* earth inside screen */}
          <g>
            <circle cx={640} cy={285} r={120} fill={C.blue} stroke="#3DFF8A" strokeWidth={3} />
            <path d="M560,240 q50,-40 100,-5 q30,30 -10,60 q-50,25 -80,0 q-25,-25 -10,-55z" fill={C.green} />
            <path d="M680,300 q50,-15 70,25 q5,50 -40,55 q-40,-5 -40,-40z" fill={C.green} />
            {[...Array(9)].map((_, i) => (
              <line key={i} x1={520} x2={760} y1={175 + i * 27} y2={175 + i * 27} stroke="#3DFF8A" strokeWidth={1.5} opacity={0.35} />
            ))}
            {[...Array(9)].map((_, i) => (
              <line key={`v${i}`} y1={165} y2={405} x1={530 + i * 27} x2={530 + i * 27} stroke="#3DFF8A" strokeWidth={1.5} opacity={0.35} />
            ))}
          </g>
          {/* scanlines */}
          {[...Array(45)].map((_, i) => (
            <rect key={`s${i}`} x={370} y={105 + i * 8} width={540} height={2} fill="black" opacity={0.25} />
          ))}
        </Svg>
      </AbsoluteFill>
      <div
        style={{
          position: "absolute",
          left: 0,
          right: 0,
          top: 470,
          textAlign: "center",
          fontFamily: "Arial Black, Arial, sans-serif",
          fontSize: 96,
          color: "#3DFF8A",
          transform: `scale(${0.4 + t * 0.6}) translateX(${f > 52 && f < 60 ? (random(`g${f}`) - 0.5) * 30 : 0}px)`,
          opacity: t,
          textShadow: "4px 0 #FF2D6A, -4px 0 #2DE2FF, 0 8px 0 #000",
          WebkitTextStroke: `4px ${C.out}`,
          paintOrder: "stroke",
        }}
      >
        SIMULATION?
      </div>
      <Label text="ADVANCED COMPUTER" color="#14532D" />
    </AbsoluteFill>
  );
};

// ---------- Transitions ----------
export type Enter = "zoomblur" | "whip" | "iris" | "slide" | "glitch" | "flash" | "none";
export const Shot: React.FC<{ enter: Enter; children: React.ReactNode }> = ({ enter, children }) => {
  const f = useCurrentFrame();
  const p = ease(f / 7);
  let style: React.CSSProperties = {};
  if (enter === "zoomblur") style = { transform: `scale(${1.6 - 0.6 * p})`, filter: `blur(${(1 - p) * 18}px)`, opacity: Math.min(1, p * 2) };
  if (enter === "whip") style = { transform: `translateX(${(1 - p) * 1400}px)`, filter: `blur(${(1 - p) * 30}px)` };
  if (enter === "slide") style = { transform: `translateY(${(1 - p) * 760}px)` };
  if (enter === "iris") style = { clipPath: `circle(${p * 80}% at 50% 50%)` };
  if (enter === "glitch") style = { transform: `translateX(${f < 6 ? (random(`gl${f}`) - 0.5) * 80 : 0}px)`, filter: f < 6 ? "hue-rotate(90deg) saturate(2)" : undefined };
  return <AbsoluteFill style={style}>{children}</AbsoluteFill>;
};

export const GlitchBars: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{ mixBlendMode: "screen", pointerEvents: "none" }}>
      {[...Array(7)].map((_, i) => (
        <div
          key={i}
          style={{
            position: "absolute",
            left: 0,
            right: 0,
            top: `${random(`by${i}-${f}`) * 100}%`,
            height: 8 + random(`bh${i}-${f}`) * 40,
            background: i % 2 ? "rgba(255,45,106,0.7)" : "rgba(45,226,255,0.7)",
            transform: `translateX(${(random(`bx${i}-${f}`) - 0.5) * 200}px)`,
          }}
        />
      ))}
    </AbsoluteFill>
  );
};
