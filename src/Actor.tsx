import React from "react";
import { useCurrentFrame } from "remotion";
import { C } from "./Scenes2D";

// Poori body wala 2D character (desi storybook style) — jo script mein ho wahi KAAM karta hai:
// walk, run, point, think, talk, shock, write, lookup, wave, sit, type, fall, sad, cheer.
// Feet (x,y) par khada; facing 1 = right, -1 = left. Sab angles "forward" degrees (0 = seedha neeche).

export type Action =
  | "stand"
  | "walk"
  | "run"
  | "point"
  | "think"
  | "talk"
  | "shock"
  | "write"
  | "lookup"
  | "wave"
  | "sit"
  | "type"
  | "fall"
  | "sad"
  | "cheer"
  | "read"
  | "pull"
  | "throw";
export type Outfit = "casual" | "labcoat" | "suit" | "kurta" | "uniform" | "old" | "astronaut";
export type ActorProps = {
  x: number;
  y: number;
  s?: number;
  facing?: 1 | -1;
  action?: Action;
  outfit?: Outfit;
  female?: boolean;
  shirt?: string;
  skin?: string;
  hair?: string;
  beard?: boolean;
  glasses?: boolean;
  expr?: "neutral" | "happy" | "shock" | "sad" | "curious";
  speed?: number; // walk cycle speed multiplier
  delay?: number; // phase offset (frames)
  hold?: React.ReactNode; // haath mein cheez (front hand par)
};

const SW = 4;
const shade = (hex: string, k: number) => {
  const n = parseInt(hex.slice(1), 16);
  const c = (v: number) => Math.max(0, Math.min(255, Math.round(v * k)));
  return `rgb(${c(n >> 16)},${c((n >> 8) & 255)},${c(n & 255)})`;
};

// Two-segment limb. a1 = upper forward angle, a2 = lower relative forward angle.
const Limb: React.FC<{ x: number; y: number; a1: number; a2: number; l1: number; l2: number; w: number; col: string; end?: React.ReactNode; col2?: string }> = ({
  x,
  y,
  a1,
  a2,
  l1,
  l2,
  w,
  col,
  col2,
  end,
}) => (
  <g transform={`translate(${x},${y}) rotate(${-a1})`}>
    <line x1={0} y1={0} x2={0} y2={l1} stroke={C.out} strokeWidth={w + SW * 2} strokeLinecap="round" />
    <line x1={0} y1={0} x2={0} y2={l1} stroke={col} strokeWidth={w} strokeLinecap="round" />
    <g transform={`translate(0,${l1}) rotate(${-a2})`}>
      <line x1={0} y1={0} x2={0} y2={l2} stroke={C.out} strokeWidth={w + SW * 2 - 2} strokeLinecap="round" />
      <line x1={0} y1={0} x2={0} y2={l2} stroke={col2 ?? col} strokeWidth={w - 2} strokeLinecap="round" />
      <g transform={`translate(0,${l2})`}>{end}</g>
    </g>
  </g>
);

type Pose = {
  lt: number; // front leg thigh
  lk: number; // front leg knee (negative = bends back)
  bt: number;
  bk: number;
  fa: number; // front arm upper
  fe: number; // front arm elbow
  ba: number;
  be: number;
  lean: number; // torso lean forward (deg)
  bob: number; // body y offset
  head: number; // head tilt (neg = look up)
  rot?: number; // whole body rotation (fall)
};

const pose = (action: Action, f: number, speed: number): Pose => {
  const P: Pose = { lt: 4, lk: 0, bt: -4, bk: 0, fa: 6, fe: 8, ba: -6, be: 8, lean: 0, bob: Math.sin(f / 9) * 1.5, head: Math.sin(f / 23) * 2 };
  if (action === "walk" || action === "run") {
    const run = action === "run";
    const ph = f * (run ? 0.42 : 0.24) * speed;
    const A = run ? 46 : 28;
    const s = Math.sin(ph);
    const c = Math.cos(ph);
    P.lt = A * s;
    P.bt = -A * s;
    P.lk = -(run ? 70 : 42) * Math.max(0, -c) - 4; // swing leg ka ghutna mudta hai
    P.bk = -(run ? 70 : 42) * Math.max(0, c) - 4;
    P.fa = -(run ? 50 : 26) * s;
    P.ba = (run ? 50 : 26) * s;
    P.fe = run ? 85 : 18;
    P.be = run ? 85 : 18;
    P.lean = run ? 12 : 3;
    P.bob = -Math.abs(Math.sin(ph)) * (run ? 12 : 6);
    P.head = run ? 4 : Math.sin(ph * 2) * 1.5;
  }
  if (action === "point") {
    P.fa = 84 + Math.sin(f / 10) * 2;
    P.fe = 4;
  }
  if (action === "think") {
    P.fa = 28;
    P.fe = 138;
    P.ba = 20;
    P.be = 70;
    P.head = -6 + Math.sin(f / 18) * 2;
  }
  if (action === "talk") {
    P.fa = 30 + Math.sin(f / 6) * 14;
    P.fe = 50 + Math.sin(f / 5) * 15;
    P.ba = 15 + Math.sin(f / 7 + 1) * 8;
    P.be = 40;
  }
  if (action === "shock") {
    P.fa = 150;
    P.fe = 30;
    P.ba = 150;
    P.be = 30;
    P.head = 4;
    P.bob = Math.sin(f * 1.3) * 2;
  }
  if (action === "write") {
    P.fa = 72 + Math.sin(f / 3) * 8;
    P.fe = 30 + Math.cos(f / 3) * 10;
    P.ba = 10;
    P.be = 20;
  }
  if (action === "read") {
    P.fa = 40;
    P.fe = 80;
    P.ba = 35;
    P.be = 85;
    P.head = 10;
  }
  if (action === "lookup") {
    P.head = -18;
    P.fa = 10;
    P.ba = -8;
  }
  if (action === "wave") {
    P.fa = 165;
    P.fe = 25 * Math.sin(f / 3);
  }
  if (action === "cheer") {
    P.fa = 160 + Math.sin(f / 3) * 8;
    P.fe = 10;
    P.ba = 160 + Math.cos(f / 3) * 8;
    P.be = 10;
    P.bob = -Math.abs(Math.sin(f / 4)) * 14;
  }
  if (action === "sad") {
    P.head = 16;
    P.lean = 6;
    P.fa = 2;
    P.ba = -2;
  }
  if (action === "sit" || action === "type") {
    P.lt = 88;
    P.lk = -88;
    P.bt = 80;
    P.bk = -80;
    P.bob = 70;
    if (action === "type") {
      P.fa = 40;
      P.fe = 50 + (f % 6 < 3 ? 6 : 0);
      P.ba = 36;
      P.be = 52 + (f % 6 < 3 ? 0 : 6);
    }
  }
  if (action === "pull") {
    P.fa = 80 + Math.sin(f / 4) * 4;
    P.fe = 0;
    P.ba = 76 + Math.sin(f / 4) * 4;
    P.be = 0;
    P.lean = -16;
    P.lt = 30;
    P.lk = -10;
    P.bt = -22;
    P.bk = -8;
  }
  if (action === "throw") {
    const k = Math.min(1, (f % 40) / 12);
    P.fa = -40 + k * 190;
    P.fe = 20 - k * 20;
    P.lean = -6 + k * 14;
  }
  if (action === "fall") {
    P.rot = Math.min(85, f * 7);
    P.fa = 120;
    P.ba = 140;
    P.lt = 20;
    P.bt = -20;
  }
  return P;
};

export const Actor: React.FC<ActorProps> = ({
  x,
  y,
  s = 1,
  facing = 1,
  action = "stand",
  outfit = "casual",
  female = false,
  shirt = C.shirt,
  skin = C.skin,
  hair = C.hair,
  beard = false,
  glasses = false,
  expr = "neutral",
  speed = 1,
  delay = 0,
  hold,
}) => {
  const fr = useCurrentFrame() + delay;
  const p = pose(action, fr, speed);
  const top =
    outfit === "labcoat" ? "#F4F1EA" : outfit === "suit" ? "#2B2F3A" : outfit === "uniform" ? "#4E5B3A" : outfit === "old" ? "#8C7B65" : outfit === "astronaut" ? "#EDEDED" : shirt;
  const pants = outfit === "astronaut" ? "#DCDCDC" : outfit === "suit" ? "#22252E" : outfit === "kurta" ? "#F1E6D2" : outfit === "uniform" ? "#3F4A2E" : female ? shade(shirt, 0.75) : "#2F4466";
  const sleeve = top;
  const blink = fr % 80 > 76;
  const hipY = -150;
  const shY = -278;
  const legEnd = (dark: boolean) => (
    <ellipse cx={10} cy={2} rx={20} ry={9} fill={dark ? "#1A120D" : "#2E211A"} stroke={C.out} strokeWidth={SW - 1} />
  );
  const hand = <circle r={11} fill={skin} stroke={C.out} strokeWidth={SW - 1} />;
  const longTop = outfit === "labcoat" || outfit === "kurta" || female;
  const browY = expr === "shock" ? -8 : expr === "sad" ? 3 : expr === "curious" ? -4 : 0;
  return (
    <g transform={`translate(${x},${y}) scale(${s * facing},${s})`}>
      {/* zameen par saya */}
      {action !== "fall" ? <ellipse cx={0} cy={4} rx={60} ry={10} fill="black" opacity={0.18} /> : null}
      <g transform={`translate(0,${p.bob}) rotate(${p.rot ?? 0},0,-20)`} strokeLinejoin="round" strokeLinecap="round">
        {/* back limbs */}
        <Limb x={-4} y={hipY} a1={p.bt} a2={p.bk} l1={78} l2={74} w={26} col={shade(pants, 0.8)} end={legEnd(true)} />
        <g transform={`rotate(${-p.lean},0,${hipY})`}>
          <Limb x={-6} y={shY + 8} a1={p.ba} a2={p.be} l1={64} l2={58} w={20} col={shade(sleeve, 0.78)} col2={outfit === "casual" && !female ? shade(skin, 0.85) : shade(sleeve, 0.78)} end={<circle r={10} fill={shade(skin, 0.85)} stroke={C.out} strokeWidth={SW - 1} />} />
        </g>
        {/* front leg */}
        <Limb x={6} y={hipY} a1={p.lt} a2={p.lk} l1={78} l2={74} w={26} col={pants} end={legEnd(false)} />
        {/* torso */}
        <g transform={`rotate(${-p.lean},0,${hipY})`} stroke={C.out} strokeWidth={SW}>
          <path d={`M-38,${shY} Q0,${shY - 12} 38,${shY} L42,${hipY + 8} L-42,${hipY + 8} Z`} fill={top} />
          {longTop ? <path d={`M-42,${hipY + 4} L42,${hipY + 4} L${48},${hipY + (outfit === "labcoat" ? 90 : 62)} L-48,${hipY + (outfit === "labcoat" ? 90 : 62)} Z`} fill={top} /> : null}
          <path d={`M14,${shY - 4} Q36,${shY} 38,${shY} L42,${hipY + 8} L20,${hipY + 8} Z`} fill={shade(top, 0.82)} stroke="none" />
          {outfit === "labcoat" ? (
            <>
              <path d={`M-14,${shY - 6} L0,${shY + 40} L14,${shY - 6}`} fill={C.blue} />
              <line x1={0} y1={shY + 40} x2={0} y2={hipY + 85} />
              <rect x={14} y={shY + 30} width={18} height={14} fill="none" strokeWidth={3} />
              <line x1={20} y1={shY + 26} x2={20} y2={shY + 38} stroke={C.blue} strokeWidth={4} />
            </>
          ) : null}
          {outfit === "suit" ? (
            <>
              <path d={`M-14,${shY - 6} L0,${shY + 50} L14,${shY - 6} Z`} fill="white" />
              <path d={`M-4,${shY} L4,${shY} L6,${shY + 46} L0,${shY + 56} L-6,${shY + 46} Z`} fill={C.maroon} strokeWidth={2.5} />
            </>
          ) : null}
          {outfit === "kurta" ? <line x1={0} y1={shY - 4} x2={0} y2={shY + 46} strokeWidth={3} /> : null}
          {outfit === "uniform" ? <rect x={-30} y={hipY - 6} width={60} height={12} fill="#2A2A1A" /> : null}
          {female ? (
            <path d={`M-40,${shY + 4} Q0,${shY + 50} 40,${shY + 4} L44,${shY + 20} Q0,${shY + 70} -44,${shY + 20} Z`} fill={C.mustard} opacity={0.95} />
          ) : null}
          {/* neck + head */}
          <g transform={`rotate(${p.head},0,${shY})`}>
            <rect x={-11} y={shY - 22} width={22} height={24} fill={shade(skin, 0.85)} />
            {female ? <path d={`M-44,-330 Q-60,-260 -36,-236 L-20,-300 Z`} fill={hair} /> : null}
            <ellipse cx={0} cy={-338} rx={44} ry={50} fill={skin} />
            <ellipse cx={-38} cy={-336} rx={9} ry={12} fill={skin} />
            {/* hair */}
            {outfit === "old" ? (
              <path d="M-46,-340 Q-48,-380 -30,-370 M30,-370 Q48,-380 46,-340" fill="none" stroke="#DDD" strokeWidth={10} />
            ) : (
              <path d="M-48,-336 Q-56,-396 0,-394 Q54,-398 48,-346 Q30,-372 4,-366 Q-24,-376 -40,-356 Z" fill={hair} />
            )}
            {beard ? <path d="M-36,-326 Q-30,-282 6,-284 Q38,-286 40,-326 Q30,-300 4,-302 Q-20,-300 -36,-326 Z" fill={outfit === "old" ? "#DDD" : hair} /> : null}
            {/* face (facing side ki taraf thora shifted = 3/4 view) */}
            <g transform="translate(10,0)">
              <path d={`M-22,${-356 + browY} Q-12,${-362 + browY} -2,${-356 + browY}`} fill="none" strokeWidth={4} />
              <path d={`M14,${-356 + browY} Q24,${-362 + browY} 34,${-356 + browY}`} fill="none" strokeWidth={4} />
              {blink ? (
                <>
                  <line x1={-20} y1={-338} x2={-4} y2={-338} strokeWidth={3} />
                  <line x1={16} y1={-338} x2={32} y2={-338} strokeWidth={3} />
                </>
              ) : (
                <>
                  <ellipse cx={-12} cy={-338} rx={8} ry={expr === "shock" ? 11 : 9} fill="white" strokeWidth={2.5} />
                  <ellipse cx={24} cy={-338} rx={8} ry={expr === "shock" ? 11 : 9} fill="white" strokeWidth={2.5} />
                  <circle cx={-9} cy={action === "lookup" ? -342 : -337} r={expr === "shock" ? 3 : 4.5} fill={C.out} stroke="none" />
                  <circle cx={27} cy={action === "lookup" ? -342 : -337} r={expr === "shock" ? 3 : 4.5} fill={C.out} stroke="none" />
                </>
              )}
              {glasses ? (
                <g fill="none" strokeWidth={3}>
                  <circle cx={-12} cy={-338} r={13} />
                  <circle cx={24} cy={-338} r={13} />
                  <line x1={1} y1={-340} x2={11} y2={-340} />
                </g>
              ) : null}
              <path d="M8,-330 Q14,-318 6,-314" fill="none" strokeWidth={3} />
              <ellipse cx={-22} cy={-318} rx={7} ry={4} fill="#E07A6A" stroke="none" opacity={0.45} />
              {expr === "happy" ? (
                <path d="M-6,-306 Q8,-292 22,-306 Z" fill="#8E2A2A" strokeWidth={3} />
              ) : expr === "shock" ? (
                <ellipse cx={8} cy={-300} rx={7} ry={10} fill="#8E2A2A" strokeWidth={3} />
              ) : expr === "sad" ? (
                <path d="M-4,-298 Q8,-308 20,-298" fill="none" strokeWidth={3} />
              ) : action === "talk" ? (
                <ellipse cx={8} cy={-302} rx={8} ry={2 + Math.abs(Math.sin(fr / 2.5)) * 6} fill="#8E2A2A" strokeWidth={3} />
              ) : (
                <path d="M-2,-304 Q8,-298 18,-304" fill="none" strokeWidth={3} />
              )}
            </g>
          </g>
        </g>
        {outfit === "astronaut" ? (
          <g transform={`rotate(${-p.lean},0,${hipY})`} stroke={C.out} strokeWidth={SW}>
            <circle cx={4} cy={-336} r={64} fill="#BFE6FF" opacity={0.35} />
            <path d="M-50,-300 A64,64 0 0 1 58,-300" fill="none" stroke="white" strokeWidth={6} opacity={0.7} />
            <circle cx={4} cy={-336} r={64} fill="none" />
            <rect x={-46} y={shY - 6} width={34} height={70} rx={8} fill="#CFCFCF" transform="translate(-20,0)" />
          </g>
        ) : null}
        {/* front arm (sab se upar) */}
        <g transform={`rotate(${-p.lean},0,${hipY})`}>
          <Limb
            x={8}
            y={shY + 8}
            a1={p.fa}
            a2={p.fe}
            l1={64}
            l2={58}
            w={20}
            col={sleeve}
            col2={outfit === "casual" && !female ? skin : sleeve}
            end={
              <>
                {hold ? <g>{hold}</g> : null}
                {hand}
              </>
            }
          />
        </g>
      </g>
    </g>
  );
};
