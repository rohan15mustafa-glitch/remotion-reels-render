import React from "react";
import { AbsoluteFill, interpolate, random, useCurrentFrame, useVideoConfig } from "remotion";
import { Actor, type ActorProps } from "./Actor";
import { C, Label } from "./Scenes2D";
import { Grain } from "./DocKit";

// Data-driven 2D story scene: set (background) + actors jo script ka kaam karte hain + props + label.
// Actor x0 -> x1 chalta hai (walk/run) — camera optional follow (parallax).
export type SetKind = "street" | "lab" | "room" | "office" | "classroom" | "space" | "sky" | "village" | "city" | "stage" | "plain" | "night" | "sea" | "moon" | "roof";
export type StoryActor = Omit<ActorProps, "x" | "y"> & { x0: number; x1?: number; y?: number; from?: number; to?: number; after?: ActorProps["action"] };
export type PropKind = "board" | "laptop" | "book" | "phone" | "rocket" | "moon" | "sun" | "clock" | "money" | "question" | "bulb" | "telescope" | "flask" | "globe" | "mic" | "tree" | "car" | "paper" | "heart" | "brain" | "warning";
export type StoryProp = { kind: PropKind; x: number; y: number; s?: number; delay?: number; text?: string };
export type StorySpec = {
  set: SetKind;
  actors?: StoryActor[];
  props?: StoryProp[];
  label?: string;
  labelColor?: string;
  follow?: boolean; // camera actor[0] ke saath chale
  zoom?: [number, number];
  bubble?: { text: string; actor?: number; delay?: number };
  water?: [number, number]; // paani ki satah (y) shuru -> aakhir (sailaab)
  shake?: boolean;
};

const SW = 4;
const Svg: React.FC<{ children: React.ReactNode }> = ({ children }) => (
  <svg viewBox="0 0 1280 720" width="100%" height="100%" style={{ position: "absolute", inset: 0 }}>
    {children}
  </svg>
);

// ---------- Sets ----------
const Street: React.FC<{ cam: number }> = ({ cam }) => {
  const f = useCurrentFrame();
  const shops = ["#D7362B", "#3B7FC4", "#E3A72F", "#5FA64A", "#7A2632", "#2F5D8C", "#C46A2B"];
  return (
    <g stroke={C.out} strokeWidth={SW} strokeLinejoin="round">
      <rect x={-50} y={-50} width={1400} height={800} fill="#9FD3F0" stroke="none" />
      <g transform={`translate(${-cam * 0.15},0)`}>
        {[...Array(8)].map((_, i) => (
          <ellipse key={i} cx={i * 380 - 100 + ((f * 0.3) % 380)} cy={90 + (i % 3) * 25} rx={70} ry={22} fill="white" stroke="none" opacity={0.85} />
        ))}
      </g>
      <g transform={`translate(${-(cam * 0.45) % 1800},0)`}>
        {[...Array(16)].map((_, i) => (
          <rect key={i} x={i * 230 - 200} y={200 + (i % 3) * 30} width={200} height={400} fill={i % 2 ? "#C9A57A" : "#B88E62"} opacity={0.6} stroke="none" />
        ))}
      </g>
      <g transform={`translate(${-cam % 2240},0)`}>
        {[...Array(18)].map((_, i) => {
          const x = i * 280 - 200;
          const col = shops[i % shops.length];
          return (
            <g key={i}>
              <rect x={x} y={250} width={270} height={330} fill={i % 2 ? C.wall : C.wallSh} />
              <rect x={x + 20} y={290} width={230} height={40} fill={col} />
              <rect x={x + 30} y={370} width={90} height={100} fill="#6FA8C9" />
              <rect x={x + 150} y={380} width={90} height={200} fill="#6B4A2E" />
              <path d={`M${x + 10},350 L${x + 260},350 L${x + 240},330 L${x + 30},330 Z`} fill={col} opacity={0.85} />
            </g>
          );
        })}
      </g>
      <rect x={-50} y={575} width={1400} height={40} fill="#BDB2A0" />
      <rect x={-50} y={612} width={1400} height={130} fill="#5E5A57" />
      <g transform={`translate(${-(cam * 1.0) % 200},0)`}>
        {[...Array(9)].map((_, i) => (
          <rect key={i} x={i * 200} y={680} width={100} height={10} fill="#F2E6C2" stroke="none" />
        ))}
      </g>
    </g>
  );
};

const Lab: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <g stroke={C.out} strokeWidth={SW} strokeLinejoin="round">
      <rect x={-50} y={-50} width={1400} height={650} fill="#CFE3E6" stroke="none" />
      <rect x={-50} y={-50} width={1400} height={120} fill="#B7D0D4" stroke="none" />
      {[0, 1, 2, 3].map((i) => (
        <rect key={i} x={80 + i * 300} y={110} width={200} height={130} fill="#E8F4F5" />
      ))}
      <rect x={-50} y={585} width={1400} height={160} fill="#8FA6AA" />
      {/* shelf */}
      <rect x={760} y={270} width={420} height={16} fill="#6B4A2E" />
      {[0, 1, 2, 3, 4].map((i) => (
        <path key={i} d={`M${790 + i * 80},270 l0,-40 l-14,-30 l40,0 l-14,30 l0,40 z`} fill={["#3DFF8A", "#4DD0FF", "#FF6B6B", "#E3A72F", "#B08CFF"][i]} opacity={0.85} />
      ))}
      {/* table with flasks */}
      <rect x={720} y={470} width={500} height={24} fill="#EDEDED" />
      <rect x={740} y={494} width={20} height={95} fill="#999" />
      <rect x={1180} y={494} width={20} height={95} fill="#999" />
      <path d="M820,470 l0,-50 l-30,-40 l70,0 l-30,40 l0,50 z" fill="#3DFF8A" opacity={0.85} />
      {[0, 1, 2].map((i) => (
        <circle key={i} cx={830 + Math.sin(f / 5 + i) * 6} cy={400 - ((f * 2 + i * 20) % 60)} r={5} fill="white" opacity={0.8} />
      ))}
      <rect x={950} y={380} width={150} height={90} rx={6} fill="#2B2F3A" />
      <path d={`M965,440 ${[...Array(8)].map((_, i) => `L${975 + i * 16},${425 + Math.sin(f / 4 + i) * 14}`).join(" ")}`} fill="none" stroke="#3DFF8A" strokeWidth={3} />
    </g>
  );
};

const Room: React.FC = () => (
  <g stroke={C.out} strokeWidth={SW}>
    <rect x={-50} y={-50} width={1400} height={650} fill={C.wall} stroke="none" />
    <rect x={-50} y={-50} width={260} height={650} fill={C.wallSh} stroke="none" />
    <rect x={150} y={130} width={240} height={200} fill="#9FD3F0" />
    <line x1={270} y1={130} x2={270} y2={330} />
    <rect x={560} y={140} width={140} height={180} fill={C.mustard} transform="rotate(-3,630,230)" />
    <rect x={-50} y={585} width={1400} height={160} fill={C.floor} />
    <rect x={900} y={430} width={300} height={22} fill="#6B4A2E" />
    <rect x={920} y={452} width={18} height={135} fill="#6B4A2E" />
    <rect x={1160} y={452} width={18} height={135} fill="#6B4A2E" />
  </g>
);

const Office: React.FC = () => (
  <g stroke={C.out} strokeWidth={SW}>
    <rect x={-50} y={-50} width={1400} height={650} fill="#DCD3C4" stroke="none" />
    {[0, 1, 2, 3, 4].map((i) => (
      <rect key={i} x={40 + i * 260} y={90} width={200} height={300} fill="#A9C7DB" />
    ))}
    {[0, 1, 2, 3, 4].map((i) => (
      <g key={`b${i}`}>
        <rect x={60 + i * 260} y={260} width={30} height={130} fill="#5D6B7A" stroke="none" />
        <rect x={110 + i * 260} y={200} width={40} height={190} fill="#6E7E8E" stroke="none" />
      </g>
    ))}
    <rect x={-50} y={585} width={1400} height={160} fill="#6F6258" />
  </g>
);

const Classroom: React.FC = () => (
  <g stroke={C.out} strokeWidth={SW}>
    <rect x={-50} y={-50} width={1400} height={650} fill="#E6D8B8" stroke="none" />
    <rect x={300} y={90} width={680} height={330} fill="#24533F" strokeWidth={10} />
    <rect x={-50} y={585} width={1400} height={160} fill="#9A6B47" />
  </g>
);

const Space: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <g>
      <rect x={-50} y={-50} width={1400} height={800} fill="#0B1430" />
      {[...Array(90)].map((_, i) => (
        <circle key={i} cx={random(`x${i}`) * 1280} cy={random(`y${i}`) * 720} r={random(`r${i}`) * 2.4 + 0.4} fill="white" opacity={0.35 + 0.65 * Math.abs(Math.sin(f / 7 + i))} />
      ))}
      <circle cx={1050} cy={150} r={260} fill="#4FA3FF" opacity={0.06} />
    </g>
  );
};

const Sky: React.FC<{ night?: boolean }> = ({ night }) => {
  const f = useCurrentFrame();
  return (
    <g stroke={C.out} strokeWidth={SW}>
      <rect x={-50} y={-50} width={1400} height={800} fill={night ? "#16213E" : "#9FD3F0"} stroke="none" />
      {night
        ? [...Array(60)].map((_, i) => (
            <circle key={i} cx={random(`nx${i}`) * 1280} cy={random(`ny${i}`) * 420} r={random(`nr${i}`) * 2 + 0.5} fill="white" stroke="none" opacity={0.4 + 0.6 * Math.abs(Math.sin(f / 6 + i))} />
          ))
        : [...Array(5)].map((_, i) => <ellipse key={i} cx={(i * 300 + f * 0.4) % 1400 - 60} cy={80 + (i % 2) * 50} rx={80} ry={24} fill="white" stroke="none" />)}
      <path d="M-50,560 Q200,500 450,550 T950,540 T1350,560 L1350,760 L-50,760 Z" fill={night ? "#1F3A2A" : C.green} />
    </g>
  );
};

const Village: React.FC<{ cam: number }> = ({ cam }) => (
  <g stroke={C.out} strokeWidth={SW}>
    <rect x={-50} y={-50} width={1400} height={800} fill="#F5D9A8" stroke="none" />
    <circle cx={1050} cy={140} r={60} fill="#FFD25A" />
    <g transform={`translate(${-(cam * 0.4) % 1600},0)`}>
      {[...Array(10)].map((_, i) => (
        <g key={i}>
          <rect x={i * 320} y={400} width={180} height={190} fill="#C98B5E" />
          <path d={`M${i * 320 - 20},400 L${i * 320 + 90},330 L${i * 320 + 200},400 Z`} fill="#8B5A3C" />
          <rect x={i * 320 + 70} y={490} width={50} height={100} fill="#6B4A2E" />
        </g>
      ))}
    </g>
    <rect x={-50} y={585} width={1400} height={160} fill="#C7A36A" />
  </g>
);

const City: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <g stroke={C.out} strokeWidth={SW}>
      <rect x={-50} y={-50} width={1400} height={800} fill="#1A2340" stroke="none" />
      {[...Array(14)].map((_, i) => {
        const h = 200 + random(`h${i}`) * 300;
        return (
          <g key={i}>
            <rect x={i * 95 - 30} y={600 - h} width={90} height={h} fill={i % 2 ? "#2B3557" : "#36416A"} />
            {[...Array(Math.floor(h / 40))].map((_, j) => (
              <rect key={j} x={i * 95 - 15} y={620 - h + j * 40} width={16} height={14} stroke="none" fill="#FFD25A" opacity={random(`w${i}-${j}-${Math.floor(f / 20)}`) > 0.4 ? 0.85 : 0.15} />
            ))}
          </g>
        );
      })}
      <rect x={-50} y={590} width={1400} height={160} fill="#2A2A33" />
    </g>
  );
};

const Stage: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <g stroke={C.out} strokeWidth={SW}>
      <rect x={-50} y={-50} width={1400} height={800} fill="#2A1E3A" stroke="none" />
      <rect x={340} y={80} width={600} height={300} fill="#3B2B52" />
      {[...Array(5)].map((_, i) => (
        <path key={i} d={`M${380 + i * 130},100 l40,0 l-20,30 z`} fill={i % 2 ? "#1E8A3C" : "white"} />
      ))}
      <rect x={-50} y={585} width={1400} height={160} fill="#4A2A2A" />
      {/* camera flashes */}
      {[...Array(6)].map((_, i) => (random(`fl${i}-${Math.floor(f / 4)}`) > 0.8 ? <circle key={i} cx={100 + i * 200} cy={660} r={50} fill="white" stroke="none" opacity={0.7} /> : null))}
    </g>
  );
};

const Water: React.FC<{ y: number }> = ({ y }) => {
  const f = useCurrentFrame();
  const wave = (o: number, a: number) => `M-60,${y} ${[...Array(15)].map((_, i) => `Q${i * 100 - 10},${y - a + Math.sin(f / 6 + i + o) * a} ${i * 100 + 40},${y}`).join(" ")} L1400,800 L-60,800 Z`;
  return (
    <g>
      <path d={wave(0, 14)} fill="#2F7FC1" opacity={0.75} stroke={C.out} strokeWidth={3} />
      <path d={wave(2, 9)} fill="#5BA8E0" opacity={0.5} transform="translate(0,18)" />
    </g>
  );
};

const Sea: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <g stroke={C.out} strokeWidth={SW}>
      <rect x={-50} y={-50} width={1400} height={800} fill="#F6C98E" stroke="none" />
      <circle cx={1040} cy={170} r={55} fill="#FFE08A" />
      {[...Array(9)].map((_, i) => {
        const h = 120 + (i * 53) % 160;
        return <rect key={i} x={-40 + i * 80} y={470 - h} width={70} height={h + 40} fill={["#C9A57A", "#B88E62", "#D9B98A"][i % 3]} />;
      })}
      {[...Array(9)].map((_, i) => (
        <rect key={`w${i}`} x={-25 + i * 80} y={400 - ((i * 53) % 160) + 40} width={14} height={12} fill="#FFE08A" stroke="none" />
      ))}
      <path d={`M-50,500 ${[...Array(15)].map((_, i) => `Q${i * 100 + 50},${490 + Math.sin(f / 7 + i) * 10} ${i * 100 + 100},500`).join(" ")} L1400,800 L-50,800 Z`} fill="#2F7FC1" />
      <path d={`M-50,540 ${[...Array(15)].map((_, i) => `Q${i * 100 + 50},${532 + Math.sin(f / 5 + i * 2) * 8} ${i * 100 + 100},540`).join(" ")} L1400,800 L-50,800 Z`} fill="#4E9AD6" stroke="none" />
    </g>
  );
};

const MoonGround: React.FC = () => (
  <g stroke={C.out} strokeWidth={SW}>
    <rect x={-50} y={-50} width={1400} height={800} fill="#05070F" stroke="none" />
    {[...Array(70)].map((_, i) => (
      <circle key={i} cx={random(`mx${i}`) * 1280} cy={random(`my${i}`) * 420} r={random(`mr${i}`) * 2 + 0.4} fill="white" stroke="none" opacity={0.7} />
    ))}
    <g transform="translate(1040,150)">
      <circle r={70} fill={C.blue} />
      <path d="M-40,-20 q30,-30 60,-5 q15,20 -10,35 q-30,10 -50,-30z" fill={C.green} />
    </g>
    <path d="M-50,520 Q300,470 640,510 T1350,500 L1350,800 L-50,800 Z" fill="#B9B4A8" />
    {[[200, 600, 50], [800, 640, 70], [1100, 560, 35], [500, 700, 40]].map(([x, y, r], i) => (
      <ellipse key={i} cx={x} cy={y} rx={r} ry={r * 0.3} fill="#9E998D" strokeWidth={3} />
    ))}
  </g>
);

const Roof: React.FC = () => (
  <g stroke={C.out} strokeWidth={SW}>
    <Sky night />
    {[...Array(8)].map((_, i) => (
      <rect key={i} x={i * 170 - 30} y={430 + (i % 3) * 30} width={150} height={300} fill="#24304F" />
    ))}
    <rect x={-50} y={600} width={1400} height={200} fill="#6B5A4A" />
    <rect x={-50} y={585} width={1400} height={22} fill="#8B7A6A" />
  </g>
);

const SetBg: React.FC<{ set: SetKind; cam: number }> = ({ set, cam }) => {
  if (set === "street") return <Street cam={cam} />;
  if (set === "lab") return <Lab />;
  if (set === "room") return <Room />;
  if (set === "office") return <Office />;
  if (set === "classroom") return <Classroom />;
  if (set === "space") return <Space />;
  if (set === "sky") return <Sky />;
  if (set === "night") return <Sky night />;
  if (set === "village") return <Village cam={cam} />;
  if (set === "city") return <City />;
  if (set === "stage") return <Stage />;
  if (set === "sea") return <Sea />;
  if (set === "moon") return <MoonGround />;
  if (set === "roof") return <Roof />;
  return <rect x={-50} y={-50} width={1400} height={800} fill="#F1E4C8" />;
};

// ---------- Props ----------
export const Prop: React.FC<StoryProp> = ({ kind, x, y, s = 1, delay = 0, text }) => {
  const f = useCurrentFrame() - delay;
  if (f < 0) return null;
  const pop = Math.min(1, f / 8);
  const sc = s * (pop < 1 ? 0.4 + pop * 0.7 - Math.max(0, pop - 0.85) * 0.6 : 1);
  const bob = Math.sin(f / 10) * 4;
  const st = { stroke: C.out, strokeWidth: SW, strokeLinejoin: "round" as const };
  let el: React.ReactNode = null;
  if (kind === "board")
    el = (
      <g {...st}>
        <rect x={-180} y={-130} width={360} height={220} fill="#24533F" strokeWidth={8} />
        <text x={0} y={-10} textAnchor="middle" fontFamily="Comic Sans MS, Arial" fontSize={36} fill="white" stroke="none">
          {(text ?? "E = mc²").slice(0, Math.floor(f / 2))}
        </text>
        <line x1={-20} y1={90} x2={-60} y2={170} />
        <line x1={20} y1={90} x2={60} y2={170} />
      </g>
    );
  if (kind === "laptop")
    el = (
      <g {...st}>
        <rect x={-70} y={-90} width={140} height={90} rx={6} fill="#2B2F3A" />
        <rect x={-60} y={-82} width={120} height={74} fill="#1F6FB2" />
        {[0, 1, 2].map((i) => (
          <rect key={i} x={-50} y={-72 + i * 20} width={Math.min(100, ((f * 4 + i * 30) % 120))} height={8} fill="#BFE6FF" stroke="none" />
        ))}
        <path d="M-90,0 L90,0 L80,14 L-80,14 Z" fill="#9AA3AF" />
      </g>
    );
  if (kind === "book")
    el = (
      <g {...st} transform={`translate(0,${bob})`}>
        <path d="M0,-40 Q-40,-55 -80,-40 L-80,30 Q-40,15 0,30 Z" fill="#FFF3DC" />
        <path d="M0,-40 Q40,-55 80,-40 L80,30 Q40,15 0,30 Z" fill="#FFF3DC" />
        <path d="M-80,30 L-84,40 Q-40,25 0,40 Q40,25 84,40 L80,30" fill={C.maroon} />
      </g>
    );
  if (kind === "phone")
    el = (
      <g {...st} transform={`translate(0,${bob})`}>
        <rect x={-34} y={-62} width={68} height={124} rx={12} fill="#22252E" />
        <rect x={-27} y={-52} width={54} height={100} rx={4} fill="#4DD0FF" />
      </g>
    );
  if (kind === "rocket") {
    const up = Math.max(0, f - 10) ** 1.6 * 0.8;
    el = (
      <g {...st} transform={`translate(0,${-up})`}>
        <path d="M0,-90 Q34,-50 30,30 L-30,30 Q-34,-50 0,-90 Z" fill="#EDEDED" />
        <circle cx={0} cy={-30} r={14} fill="#4DD0FF" />
        <path d="M-30,0 L-55,40 L-30,30 Z M30,0 L55,40 L30,30 Z" fill={C.shirt} />
        <path d={`M-20,32 Q0,${90 + Math.sin(f) * 15} 20,32 Z`} fill="#FFB020" />
      </g>
    );
  }
  if (kind === "moon")
    el = (
      <g {...st}>
        <circle r={80} fill="#E7E2D3" />
        <circle cx={-25} cy={-20} r={14} fill="#CFC8B4" strokeWidth={2} />
        <circle cx={30} cy={20} r={20} fill="#CFC8B4" strokeWidth={2} />
        <circle cx={-10} cy={40} r={9} fill="#CFC8B4" strokeWidth={2} />
      </g>
    );
  if (kind === "sun")
    el = (
      <g {...st} transform={`rotate(${f})`}>
        {[...Array(12)].map((_, i) => (
          <path key={i} d="M-10,-100 L0,-130 L10,-100 Z" fill="#FFB020" transform={`rotate(${i * 30})`} />
        ))}
        <circle r={90} fill="#FFD25A" />
      </g>
    );
  if (kind === "clock")
    el = (
      <g {...st}>
        <circle r={70} fill={C.cream} />
        <line x1={0} y1={0} x2={0} y2={-50} transform={`rotate(${f * 12})`} strokeWidth={6} />
        <line x1={0} y1={0} x2={0} y2={-32} transform={`rotate(${f})`} strokeWidth={8} />
        <circle r={6} fill={C.out} />
      </g>
    );
  if (kind === "money")
    el = (
      <g {...st}>
        {[0, 1, 2].map((i) => (
          <g key={i} transform={`translate(${i * 18 - 18},${-i * 14 + Math.sin(f / 6 + i) * 4})`}>
            <rect x={-70} y={-35} width={140} height={70} rx={6} fill="#5FA64A" />
            <circle r={20} fill="#3E7A2E" />
            <text y={9} textAnchor="middle" fontSize={26} fontFamily="Arial Black" fill="#E6F5D6" stroke="none">
              {text ?? "$"}
            </text>
          </g>
        ))}
      </g>
    );
  if (kind === "question")
    el = (
      <text y={bob} textAnchor="middle" fontFamily="Arial Black" fontSize={130} fill={C.mustard} stroke={C.out} strokeWidth={6} paintOrder="stroke">
        ?
      </text>
    );
  if (kind === "bulb")
    el = (
      <g {...st}>
        <circle r={90} fill="#FFE680" stroke="none" opacity={0.3 + 0.2 * Math.sin(f / 3)} />
        <circle cy={-10} r={50} fill="#FFE680" />
        <rect x={-22} y={38} width={44} height={30} fill="#9AA3AF" />
      </g>
    );
  if (kind === "telescope")
    el = (
      <g {...st}>
        <rect x={-110} y={-30} width={200} height={44} rx={8} fill={C.blue} transform="rotate(-30)" />
        <line x1={0} y1={0} x2={-50} y2={130} strokeWidth={8} />
        <line x1={0} y1={0} x2={50} y2={130} strokeWidth={8} />
      </g>
    );
  if (kind === "flask")
    el = (
      <g {...st}>
        <path d="M-20,-80 L-20,-20 L-60,60 L60,60 L20,-20 L20,-80 Z" fill="#3DFF8A" opacity={0.9} />
        {[0, 1, 2].map((i) => (
          <circle key={i} cx={Math.sin(f / 4 + i) * 10} cy={-90 - ((f * 2 + i * 25) % 70)} r={7} fill="white" strokeWidth={2} />
        ))}
      </g>
    );
  if (kind === "globe")
    el = (
      <g {...st} transform={`translate(0,${bob})`}>
        <circle r={110} fill={C.blue} />
        <g clipPath="circle(110px)">
          <path d={`M${-60 + ((f * 2) % 60)},-40 q40,-40 90,-5 q25,25 -10,50 q-45,20 -70,0 z`} fill={C.green} />
          <path d={`M${20 + ((f * 2) % 60)},30 q40,-10 55,20 q5,40 -30,45 q-35,-5 -30,-35 z`} fill={C.green} />
        </g>
      </g>
    );
  if (kind === "mic")
    el = (
      <g {...st}>
        <rect x={-14} y={-60} width={28} height={50} rx={14} fill="#333" />
        <line x1={0} y1={-10} x2={0} y2={160} strokeWidth={6} />
        <rect x={-120} y={20} width={240} height={140} fill="#6B4A2E" />
      </g>
    );
  if (kind === "tree")
    el = (
      <g {...st}>
        <rect x={-16} y={-80} width={32} height={90} fill="#6B4A2E" />
        <circle cy={-130} r={80} fill={C.green} transform={`rotate(${Math.sin(f / 15) * 2},0,0)`} />
      </g>
    );
  if (kind === "car")
    el = (
      <g {...st}>
        <path d="M-110,0 L-110,-40 L-60,-45 L-35,-85 L50,-85 L80,-45 L120,-40 L120,0 Z" fill={C.shirt} />
        <path d="M-25,-78 L-48,-46 L5,-46 L5,-78 Z M15,-78 L15,-46 L66,-46 L45,-78 Z" fill="#BFE6FF" />
        {[-65, 75].map((cx) => (
          <g key={cx} transform={`translate(${cx},0) rotate(${f * 12})`}>
            <circle r={24} fill="#222" />
            <line x1={-14} y1={0} x2={14} y2={0} stroke="#888" />
          </g>
        ))}
      </g>
    );
  if (kind === "paper")
    el = (
      <g {...st} transform={`rotate(-4) translate(0,${bob})`}>
        <rect x={-110} y={-140} width={220} height={280} fill="#FFFDF5" />
        <text x={0} y={-95} textAnchor="middle" fontFamily="Georgia" fontWeight={700} fontSize={22} fill={C.out} stroke="none">
          {text ?? "RESEARCH"}
        </text>
        {[...Array(8)].map((_, i) => (
          <rect key={i} x={-85} y={-70 + i * 24} width={i === 3 ? Math.min(170, f * 8) : 170} height={i === 3 ? 14 : 6} fill={i === 3 ? "#FFE34D" : "#9A8F80"} stroke="none" opacity={i === 3 ? 0.9 : 1} />
        ))}
      </g>
    );
  if (kind === "heart")
    el = (
      <path {...st} d="M0,30 C-80,-30 -50,-90 0,-55 C50,-90 80,-30 0,30 Z" fill="#E0464E" transform={`scale(${1 + Math.max(0, Math.sin(f / 4)) * 0.12})`} />
    );
  if (kind === "brain")
    el = (
      <g {...st}>
        <ellipse rx={100} ry={75} fill="#F2A6B3" />
        <path d="M-60,-30 q20,-20 40,0 q20,20 40,0 q20,-20 40,0 M-70,10 q25,-15 45,5 q25,20 50,0 q20,-15 40,5 M-40,45 q20,-12 40,0 q20,12 40,0" fill="none" strokeWidth={3} />
        {[...Array(6)].map((_, i) => (
          <circle key={i} cx={Math.cos(i + f / 8) * 70} cy={Math.sin(i * 2 + f / 8) * 45} r={5} fill="#FFE680" stroke="none" opacity={0.5 + 0.5 * Math.sin(f / 3 + i)} />
        ))}
      </g>
    );
  if (kind === "warning")
    el = (
      <g {...st}>
        <path d="M0,-90 L90,70 L-90,70 Z" fill={f % 16 < 8 ? "#FFD400" : "#FFB020"} strokeWidth={6} />
        <text y={52} textAnchor="middle" fontFamily="Arial Black" fontSize={100} fill={C.out} stroke="none">
          !
        </text>
      </g>
    );
  return <g transform={`translate(${x},${y}) scale(${sc})`}>{el}</g>;
};

const Bubble: React.FC<{ text: string; x: number; y: number }> = ({ text, x, y }) => {
  const f = useCurrentFrame();
  const sc = Math.min(1, f / 6);
  const w = Math.max(160, text.length * 19 + 50);
  return (
    <g transform={`translate(${x},${y}) scale(${sc})`} stroke={C.out} strokeWidth={4}>
      <rect x={-w / 2} y={-70} width={w} height={70} rx={30} fill="white" />
      <path d="M-10,-2 L-30,30 L12,-2 Z" fill="white" />
      <text x={0} y={-25} textAnchor="middle" fontFamily="Arial Black" fontSize={30} fill={C.out} stroke="none">
        {text}
      </text>
    </g>
  );
};

export const StoryScene: React.FC<{ spec: StorySpec }> = ({ spec }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const p = f / Math.max(1, durationInFrames);
  const actors = spec.actors ?? [];
  const pos = (a: StoryActor) => {
    const from = a.from ?? 0;
    const to = a.to ?? 1;
    const t = Math.min(1, Math.max(0, (p - from) / Math.max(0.01, to - from)));
    return a.x0 + ((a.x1 ?? a.x0) - a.x0) * t;
  };
  // camera follow: actor[0] screen par center ke qareeb rahe (world scrolls)
  const lead = actors[0];
  const cam = spec.follow && lead ? pos(lead) - lead.x0 : 0;
  const [z0, z1] = spec.zoom ?? [1.0, 1.08];
  const zoom = z0 + (z1 - z0) * p;
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <AbsoluteFill style={{ transform: `scale(${zoom}) translate(${spec.shake ? Math.sin(f * 2.1) * 6 : 0}px,${spec.shake ? Math.cos(f * 2.7) * 4 : 0}px)`, transformOrigin: "50% 55%" }}>
        <Svg>
          <SetBg set={spec.set} cam={cam} />
          {(spec.props ?? []).map((pr, i) => (
            <Prop key={`p${i}`} {...pr} />
          ))}
          {actors.map((a, i) => {
            const { x0, x1, y, from, to, action, ...rest } = a;
            void x1; void from; void to;
            const moving = a.x1 !== undefined && a.x1 !== a.x0;
            const tt = (p - (a.from ?? 0)) / Math.max(0.01, (a.to ?? 1) - (a.from ?? 0));
            const act = moving && tt > 1 ? a.after ?? "stand" : moving && tt < 0 ? "stand" : action;
            const sx = spec.follow && i === 0 ? x0 : pos(a) - (spec.follow ? cam : 0);
            return <Actor key={`a${i}`} x={sx} y={y ?? 600} s={a.s ?? 0.8} action={act} {...rest} />;
          })}
          {spec.water ? <Water y={spec.water[0] + (spec.water[1] - spec.water[0]) * Math.min(1, p * 1.3)} /> : null}
          {spec.bubble ? (
            f >= (spec.bubble.delay ?? 6) ? (
              <g>
                {(() => {
                  const a = actors[spec.bubble!.actor ?? 0];
                  const ax = a ? (spec.follow && spec.bubble!.actor === 0 ? a.x0 : pos(a) - (spec.follow ? cam : 0)) : 640;
                  const sc = a?.s ?? 0.8;
                  return <BubbleAt text={spec.bubble!.text} x={ax + 60 * sc} y={(a?.y ?? 600) - 420 * sc} delay={spec.bubble!.delay ?? 6} />;
                })()}
              </g>
            ) : null
          ) : null}
        </Svg>
      </AbsoluteFill>
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at center, rgba(0,0,0,0) 62%, rgba(0,0,0,0.35) 100%)" }} />
      <Grain opacity={0.06} />
      {spec.label ? <Label text={spec.label} color={spec.labelColor ?? "#1D4ED8"} /> : null}
    </AbsoluteFill>
  );
};

const BubbleAt: React.FC<{ text: string; x: number; y: number; delay: number }> = ({ text, x, y, delay }) => {
  const f = useCurrentFrame();
  return f >= delay ? <BubbleInner text={text} x={x} y={y} k={Math.min(1, (f - delay) / 6)} /> : null;
};
const BubbleInner: React.FC<{ text: string; x: number; y: number; k: number }> = ({ text, x, y, k }) => {
  const w = Math.max(160, text.length * 19 + 50);
  return (
    <g transform={`translate(${x},${y}) scale(${k})`} stroke={C.out} strokeWidth={4}>
      <rect x={-w / 2} y={-70} width={w} height={70} rx={30} fill="white" />
      <path d="M-10,-2 L-30,30 L12,-2 Z" fill="white" />
      <text x={0} y={-25} textAnchor="middle" fontFamily="Arial Black" fontSize={30} fill={C.out} stroke="none">
        {text}
      </text>
    </g>
  );
};
void Bubble;
void interpolate;
