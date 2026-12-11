import React from "react";
import { AbsoluteFill, interpolate, random, spring, useCurrentFrame, useVideoConfig } from "remotion";

// 2D animated b-roll scenes (reference pattern: dark bg, slow push-in, bold labels, typewriter text).

export type BRollKind =
  | "grid"
  | "planet"
  | "game"
  | "paper"
  | "three"
  | "counter"
  | "bits"
  | "blackhole"
  | "pixels"
  | "doubleslit"
  | "brain"
  | "quote";

export type BRollSpec = {
  atSec: number;
  durSec: number;
  kind: BRollKind;
  title?: string;
  sub?: string;
  year?: string;
  active?: number; // three: which card (0 = all)
  value?: number; // counter
};

const FONT = "Arial Black, Arial, sans-serif";
const BODY = "Arial, sans-serif";

const useU = () => useVideoConfig().width / 1280;

// Slow push-in on every scene (Ken Burns)
const Push: React.FC<{ children: React.ReactNode; dur: number }> = ({ children, dur }) => {
  const frame = useCurrentFrame();
  const s = interpolate(frame, [0, dur], [1, 1.08]);
  return <AbsoluteFill style={{ transform: `scale(${s})` }}>{children}</AbsoluteFill>;
};

const Bg: React.FC<{ a?: string; b?: string }> = ({ a = "#141432", b = "#050510" }) => (
  <AbsoluteFill style={{ background: `radial-gradient(ellipse at 50% 40%, ${a} 0%, ${b} 75%)` }} />
);

const Stars: React.FC<{ n?: number }> = ({ n = 120 }) => {
  const frame = useCurrentFrame();
  const { width, height } = useVideoConfig();
  return (
    <AbsoluteFill>
      {new Array(n).fill(0).map((_, i) => {
        const x = random(`sx${i}`) * width;
        const y = random(`sy${i}`) * height;
        const tw = 0.4 + 0.6 * Math.abs(Math.sin(frame / 20 + i));
        const r = 1 + random(`sr${i}`) * 2;
        return (
          <div
            key={i}
            style={{ position: "absolute", left: x, top: y, width: r, height: r, borderRadius: r, background: "white", opacity: tw }}
          />
        );
      })}
    </AbsoluteFill>
  );
};

const Label: React.FC<{ text?: string; sub?: string; y?: string }> = ({ text, sub, y = "7%" }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const u = useU();
  if (!text) return null;
  const s = spring({ frame: frame - 6, fps, config: { damping: 14 } });
  return (
    <div style={{ position: "absolute", top: y, width: "100%", textAlign: "center", opacity: s, transform: `translateY(${(1 - s) * 20 * u}px)` }}>
      <span
        style={{
          fontFamily: FONT,
          fontSize: 46 * u,
          color: "white",
          background: "#1D4ED8",
          padding: `${6 * u}px ${20 * u}px`,
          borderRadius: 6 * u,
        }}
      >
        {text}
      </span>
      {sub ? (
        <div style={{ fontFamily: BODY, fontWeight: 700, fontSize: 26 * u, color: "#FFD400", marginTop: 14 * u }}>{sub}</div>
      ) : null}
    </div>
  );
};

// ---------- scenes ----------

const Grid: React.FC<BRollSpec> = ({ title, sub }) => {
  const frame = useCurrentFrame();
  const { width, height } = useVideoConfig();
  const u = useU();
  const cols = 26;
  return (
    <>
      <Bg a="#0B2A1A" b="#020806" />
      {/* perspective floor grid */}
      <AbsoluteFill style={{ perspective: 600 * u }}>
        <div
          style={{
            position: "absolute",
            left: "-50%",
            width: "200%",
            top: "55%",
            height: "90%",
            transform: "rotateX(70deg)",
            backgroundImage:
              "linear-gradient(rgba(0,255,140,0.5) 1px, transparent 1px), linear-gradient(90deg, rgba(0,255,140,0.5) 1px, transparent 1px)",
            backgroundSize: `${60 * u}px ${60 * u}px`,
            backgroundPosition: `0 ${frame * 3 * u}px`,
          }}
        />
      </AbsoluteFill>
      {/* digital rain */}
      {new Array(cols).fill(0).map((_, i) => {
        const speed = 4 + random(`v${i}`) * 6;
        const y = ((frame * speed * u + random(`o${i}`) * height) % (height * 1.3)) - height * 0.3;
        const chars = new Array(10).fill(0).map((__, k) => (random(`c${i}-${k}-${Math.floor(frame / 6)}`) > 0.5 ? "1" : "0")).join("\n");
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: (i / cols) * width,
              top: y,
              whiteSpace: "pre",
              fontFamily: "Consolas, monospace",
              fontSize: 20 * u,
              lineHeight: 1.1,
              color: "#22FF88",
              opacity: 0.55,
              textShadow: "0 0 8px #22FF88",
            }}
          >
            {chars}
          </div>
        );
      })}
      <Label text={title} sub={sub} />
    </>
  );
};

const Planet: React.FC<BRollSpec> = ({ title, sub }) => {
  const frame = useCurrentFrame();
  const u = useU();
  const size = 380 * u;
  return (
    <>
      <Bg a="#0A1430" b="#000004" />
      <Stars />
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
        <div
          style={{
            width: size,
            height: size,
            borderRadius: "50%",
            backgroundColor: "#1D5FA8",
            backgroundImage: [
              "radial-gradient(circle at 30% 30%, rgba(255,255,255,0.35), transparent 45%)",
              "radial-gradient(ellipse 18% 26% at 20% 40%, #3F8F4E 60%, transparent 62%)",
              "radial-gradient(ellipse 12% 18% at 28% 70%, #4E9A57 60%, transparent 62%)",
              "radial-gradient(ellipse 22% 14% at 62% 30%, #6B8F3E 60%, transparent 62%)",
              "radial-gradient(ellipse 10% 20% at 70% 62%, #C2A25A 60%, transparent 62%)",
              "radial-gradient(ellipse 30% 6% at 45% 8%, rgba(255,255,255,0.8) 60%, transparent 62%)",
            ].join(","),
            backgroundSize: `100% 100%, ${size * 2}px 100%, ${size * 2}px 100%, ${size * 2}px 100%, ${size * 2}px 100%, ${size * 2}px 100%`,
            backgroundRepeat: "no-repeat, repeat-x, repeat-x, repeat-x, repeat-x, repeat-x",
            backgroundPosition: `0 0, ${-frame * 2 * u}px 0, ${-frame * 2 * u}px 0, ${-frame * 2 * u}px 0, ${-frame * 2 * u}px 0, ${-frame * 1.5 * u}px 0`,
            boxShadow: `inset -${60 * u}px -${40 * u}px ${90 * u}px rgba(0,0,0,0.85), 0 0 ${60 * u}px rgba(80,160,255,0.45)`,
          }}
        />
      </AbsoluteFill>
      <Label text={title} sub={sub} />
    </>
  );
};

const Game: React.FC<BRollSpec> = ({ title, sub }) => {
  const frame = useCurrentFrame();
  const { width, height } = useVideoConfig();
  const u = useU();
  const px = interpolate(frame, [0, 150], [width * 0.25, width * 0.6], { extrapolateRight: "clamp" });
  const ground = height * 0.68;
  const jump = Math.max(0, Math.sin(frame / 9)) * 60 * u;
  return (
    <>
      <AbsoluteFill style={{ background: "linear-gradient(#2B1B55, #5B3BA0 60%, #2B1B55)" }} />
      {/* blocks world, rendered only near the player */}
      {new Array(18).fill(0).map((_, i) => {
        const bx = (i / 18) * width;
        const dist = Math.abs(bx - px);
        const rendered = dist < 260 * u;
        const h = (1 + Math.floor(random(`h${i}`) * 4)) * 50 * u;
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: bx,
              top: ground - h,
              width: width / 18 - 4,
              height: h,
              background: rendered ? "#F59E0B" : "transparent",
              border: rendered ? "none" : `2px dashed rgba(255,255,255,0.35)`,
              boxShadow: rendered ? "inset 0 -8px 0 rgba(0,0,0,0.25)" : "none",
              transition: "none",
            }}
          />
        );
      })}
      <div style={{ position: "absolute", left: 0, top: ground, width: "100%", height: height - ground, background: "#1A1033" }} />
      {/* player */}
      <div style={{ position: "absolute", left: px - 20 * u, top: ground - 70 * u - jump, width: 40 * u, height: 70 * u }}>
        <div style={{ width: 34 * u, height: 34 * u, borderRadius: "50%", background: "#FDE68A", margin: "0 auto" }} />
        <div style={{ width: 40 * u, height: 36 * u, background: "#22D3EE", borderRadius: 8 * u }} />
      </div>
      {/* render radius */}
      <div
        style={{
          position: "absolute",
          left: px - 260 * u,
          top: ground - 260 * u,
          width: 520 * u,
          height: 520 * u,
          borderRadius: "50%",
          border: `3px solid rgba(255,212,0,0.8)`,
          boxShadow: "0 0 30px rgba(255,212,0,0.5)",
        }}
      />
      <Label text={title} sub={sub} />
    </>
  );
};

const Paper: React.FC<BRollSpec> = ({ title = "", sub, year }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const u = useU();
  const s = spring({ frame, fps, config: { damping: 14 } });
  const typed = Math.floor(interpolate(frame, [10, 10 + title.length * 1.2], [0, title.length], { extrapolateRight: "clamp" }));
  const hl = interpolate(frame, [12 + title.length * 1.2, 30 + title.length * 1.2], [0, 100], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <>
      <Bg a="#2A2418" b="#0A0806" />
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
        <div
          style={{
            width: 820 * u,
            padding: `${40 * u}px ${50 * u}px`,
            background: "#F5F1E8",
            borderRadius: 6 * u,
            boxShadow: "0 30px 80px rgba(0,0,0,0.7)",
            transform: `rotate(${(1 - s) * -6 - 1.5}deg) translateY(${(1 - s) * 200 * u}px)`,
          }}
        >
          {year ? (
            <div style={{ fontFamily: FONT, fontSize: 22 * u, color: "#B91C1C", letterSpacing: 2 }}>RESEARCH PAPER · {year}</div>
          ) : null}
          <div style={{ position: "relative", marginTop: 16 * u, fontFamily: "Georgia, serif", fontWeight: 700, fontSize: 44 * u, color: "#111", lineHeight: 1.25 }}>
            <span
              style={{
                backgroundImage: "linear-gradient(#FFE14D, #FFE14D)",
                backgroundRepeat: "no-repeat",
                backgroundSize: `${hl}% 100%`,
              }}
            >
              {title.slice(0, typed)}
            </span>
          </div>
          {sub ? <div style={{ marginTop: 22 * u, fontFamily: BODY, fontSize: 24 * u, color: "#444" }}>{sub}</div> : null}
          {new Array(4).fill(0).map((_, i) => (
            <div key={i} style={{ height: 10 * u, marginTop: 16 * u, width: `${90 - i * 12}%`, background: "#D9D2C3", borderRadius: 4 }} />
          ))}
        </div>
      </AbsoluteFill>
    </>
  );
};

const Three: React.FC<BRollSpec> = ({ active = 0, sub }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const u = useU();
  const cards = [
    { t: "#1", d: "Civilizations khatam", icon: "💥" },
    { t: "#2", d: "Dilchaspi nahi", icon: "🤷" },
    { t: "#3", d: "Simulations chal rahi", icon: "🖥️" },
  ];
  return (
    <>
      <Bg a="#1A1236" b="#06040E" />
      <AbsoluteFill style={{ flexDirection: "row", alignItems: "center", justifyContent: "center", gap: 40 * u }}>
        {cards.map((c, i) => {
          const s = spring({ frame: frame - i * 6, fps, config: { damping: 13 } });
          const on = active === 0 || active === i + 1;
          return (
            <div
              key={i}
              style={{
                width: 300 * u,
                height: 380 * u,
                borderRadius: 18 * u,
                background: on ? "linear-gradient(160deg,#2563EB,#1E3A8A)" : "#1F1F2E",
                border: on && active ? `4px solid #FFD400` : "4px solid transparent",
                opacity: s * (on ? 1 : 0.45),
                transform: `translateY(${(1 - s) * 80 * u}px) scale(${on && active ? 1.08 : 1})`,
                display: "flex",
                flexDirection: "column",
                alignItems: "center",
                justifyContent: "center",
                gap: 18 * u,
                boxShadow: on ? "0 20px 50px rgba(37,99,235,0.45)" : "none",
              }}
            >
              <div style={{ fontSize: 90 * u }}>{c.icon}</div>
              <div style={{ fontFamily: FONT, fontSize: 58 * u, color: "white" }}>{c.t}</div>
              <div style={{ fontFamily: BODY, fontWeight: 700, fontSize: 24 * u, color: "#E5E7EB", textAlign: "center", padding: `0 ${16 * u}px` }}>
                {c.d}
              </div>
            </div>
          );
        })}
      </AbsoluteFill>
      <Label text={undefined} />
      {sub ? (
        <div style={{ position: "absolute", top: "7%", width: "100%", textAlign: "center", fontFamily: FONT, fontSize: 36 * u, color: "#FFD400" }}>{sub}</div>
      ) : null}
    </>
  );
};

const Counter: React.FC<BRollSpec> = ({ value = 1000000, title, sub }) => {
  const frame = useCurrentFrame();
  const u = useU();
  const p = interpolate(frame, [5, 55], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const eased = 1 - Math.pow(1 - p, 3);
  const n = Math.round(value * eased).toLocaleString("en-US");
  return (
    <>
      <Bg a="#2A0E2E" b="#08020A" />
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", flexDirection: "column", gap: 10 * u }}>
        <div style={{ fontFamily: FONT, fontSize: 120 * u, color: p >= 1 ? "#FF3DA5" : "white", textShadow: "0 0 30px rgba(255,61,165,0.6)" }}>
          {n}
          {p >= 1 ? "+" : ""}
        </div>
        {title ? <div style={{ fontFamily: BODY, fontWeight: 700, fontSize: 34 * u, color: "#E5E7EB" }}>{title}</div> : null}
        {sub ? <div style={{ fontFamily: BODY, fontSize: 24 * u, color: "#A1A1AA" }}>{sub}</div> : null}
      </AbsoluteFill>
    </>
  );
};

const Bits: React.FC<BRollSpec> = ({ title, sub }) => {
  const frame = useCurrentFrame();
  const { width, height } = useVideoConfig();
  const u = useU();
  const N = 90;
  return (
    <>
      <Bg a="#0B1E3A" b="#02060E" />
      {new Array(N).fill(0).map((_, i) => {
        const ang = random(`a${i}`) * Math.PI * 2;
        const r0 = (0.35 + random(`r${i}`) * 0.4) * width;
        const p = interpolate(frame, [0, 70], [0, 1], { extrapolateRight: "clamp" });
        const r = r0 * (1 - p * 0.85) + 20 * u;
        const a = ang + frame / 40;
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: width / 2 + Math.cos(a) * r,
              top: height / 2 + Math.sin(a) * r * 0.6,
              fontFamily: "Consolas, monospace",
              fontWeight: 700,
              fontSize: 24 * u,
              color: i % 2 ? "#60A5FA" : "#FFD400",
              opacity: 0.85,
            }}
          >
            {i % 2}
          </div>
        );
      })}
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
        <div style={{ width: 70 * u, height: 70 * u, borderRadius: "50%", background: "radial-gradient(#fff, #60A5FA)", boxShadow: "0 0 60px #60A5FA" }} />
      </AbsoluteFill>
      <Label text={title} sub={sub} />
    </>
  );
};

const BlackHole: React.FC<BRollSpec> = ({ title, sub }) => {
  const frame = useCurrentFrame();
  const u = useU();
  const size = 560 * u;
  return (
    <>
      <AbsoluteFill style={{ background: "#000" }} />
      <Stars n={160} />
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
        <div style={{ position: "absolute", width: size, height: size, transform: "scaleY(0.32)" }}>
          <div
            style={{
              width: size,
              height: size,
              borderRadius: "50%",
              background:
                "radial-gradient(circle, transparent 30%, rgba(0,0,0,0) 31%), conic-gradient(from 0deg, #FF8A00, #FFE2A8, #FF4D00, #7A1F00, #FFB347, #FF8A00)",
              WebkitMaskImage: "radial-gradient(circle, transparent 28%, black 32%, black 62%, transparent 70%)",
              maskImage: "radial-gradient(circle, transparent 28%, black 32%, black 62%, transparent 70%)",
              transform: `rotate(${frame * 3}deg)`,
              filter: `blur(${3 * u}px)`,
            }}
          />
        </div>
        <div
          style={{
            position: "absolute",
            width: size * 0.36,
            height: size * 0.36,
            borderRadius: "50%",
            background: "#000",
            boxShadow: `0 0 ${40 * u}px ${18 * u}px rgba(255,140,0,0.55)`,
          }}
        />
      </AbsoluteFill>
      <Label text={title} sub={sub} />
    </>
  );
};

const Pixels: React.FC<BRollSpec> = ({ title, sub }) => {
  const frame = useCurrentFrame();
  const u = useU();
  const cell = interpolate(frame, [0, 90], [8, 70], { extrapolateRight: "clamp" }) * u;
  return (
    <>
      <AbsoluteFill
        style={{
          background: "radial-gradient(circle at 50% 50%, #1E3A8A, #020617)",
          backgroundColor: "#020617",
        }}
      />
      <AbsoluteFill
        style={{
          backgroundImage:
            "linear-gradient(rgba(96,165,250,0.55) 2px, transparent 2px), linear-gradient(90deg, rgba(96,165,250,0.55) 2px, transparent 2px)",
          backgroundSize: `${cell}px ${cell}px`,
          backgroundPosition: "center center",
        }}
      />
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
        <div style={{ width: cell, height: cell, background: "#FFD400", boxShadow: `0 0 ${30 * u}px #FFD400` }} />
      </AbsoluteFill>
      <Label text={title} sub={sub} />
    </>
  );
};

const DoubleSlit: React.FC<BRollSpec> = ({ title, sub }) => {
  const frame = useCurrentFrame();
  const { width, height } = useVideoConfig();
  const u = useU();
  const wallX = width * 0.42;
  const reveal = interpolate(frame, [20, 80], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <>
      <Bg a="#0F172A" b="#020617" />
      {/* source particles */}
      {new Array(14).fill(0).map((_, i) => {
        const x = ((frame * 9 * u + i * 60 * u) % (wallX - 120 * u)) + 80 * u;
        return (
          <div key={i} style={{ position: "absolute", left: x, top: height / 2 - 5 * u, width: 10 * u, height: 10 * u, borderRadius: "50%", background: "#60A5FA", boxShadow: "0 0 10px #60A5FA" }} />
        );
      })}
      {/* wall with two slits */}
      <div style={{ position: "absolute", left: wallX, top: 0, width: 24 * u, height: height * 0.38, background: "#64748B" }} />
      <div style={{ position: "absolute", left: wallX, top: height * 0.45, width: 24 * u, height: height * 0.1, background: "#64748B" }} />
      <div style={{ position: "absolute", left: wallX, top: height * 0.62, width: 24 * u, height: height * 0.38, background: "#64748B" }} />
      {/* waves */}
      {[0.415, 0.585].map((sy, k) =>
        new Array(6).fill(0).map((_, i) => {
          const r = ((frame * 4 * u + i * 70 * u) % (420 * u)) + 10;
          return (
            <div
              key={`${k}-${i}`}
              style={{
                position: "absolute",
                left: wallX + 24 * u - r,
                top: height * sy - r,
                width: r * 2,
                height: r * 2,
                borderRadius: "50%",
                border: "2px solid rgba(96,165,250,0.5)",
                clipPath: "inset(0 0 0 50%)",
              }}
            />
          );
        }),
      )}
      {/* screen with interference stripes */}
      <div
        style={{
          position: "absolute",
          left: width * 0.86,
          top: height * 0.1,
          width: 40 * u,
          height: height * 0.8,
          background: "repeating-linear-gradient(#FFD400 0 14px, #111 14px 34px)",
          opacity: reveal,
          boxShadow: "0 0 30px rgba(255,212,0,0.4)",
        }}
      />
      <Label text={title} sub={sub} />
    </>
  );
};

const Brain: React.FC<BRollSpec> = ({ title, sub }) => {
  const frame = useCurrentFrame();
  const { width, height } = useVideoConfig();
  const u = useU();
  const N = 36;
  const pts = new Array(N).fill(0).map((_, i) => {
    const a = random(`ba${i}`) * Math.PI * 2;
    const r = Math.sqrt(random(`br${i}`));
    return { x: width / 2 + Math.cos(a) * r * 300 * u, y: height * 0.42 + Math.sin(a) * r * 190 * u };
  });
  return (
    <>
      <Bg a="#2A0A3A" b="#07020C" />
      <svg width={width} height={height} style={{ position: "absolute" }}>
        {pts.map((p, i) =>
          pts.slice(i + 1).map((q, j) => {
            const d = Math.hypot(p.x - q.x, p.y - q.y);
            if (d > 140 * u) return null;
            const pulse = (Math.sin(frame / 6 + i + j) + 1) / 2;
            return <line key={`${i}-${j}`} x1={p.x} y1={p.y} x2={q.x} y2={q.y} stroke={`rgba(244,114,182,${0.15 + pulse * 0.6})`} strokeWidth={2 * u} />;
          }),
        )}
        {pts.map((p, i) => {
          const glow = (Math.sin(frame / 5 + i * 1.7) + 1) / 2;
          return <circle key={i} cx={p.x} cy={p.y} r={(4 + glow * 5) * u} fill={glow > 0.8 ? "#FFD400" : "#F472B6"} />;
        })}
      </svg>
      <Label text={title} sub={sub} />
    </>
  );
};

const Quote: React.FC<BRollSpec> = ({ title = "", sub }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const u = useU();
  const words = title.split(" ");
  return (
    <>
      <Bg a="#1B1B1B" b="#000" />
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", flexDirection: "column", gap: 20 * u, padding: `0 ${80 * u}px` }}>
        <div style={{ fontFamily: FONT, fontSize: 92 * u, color: "white", textAlign: "center", lineHeight: 1.1 }}>
          {words.map((w, i) => {
            const s = spring({ frame: frame - i * 5, fps, config: { damping: 12 } });
            return (
              <span key={i} style={{ display: "inline-block", marginRight: 22 * u, opacity: s, transform: `translateY(${(1 - s) * 40 * u}px)`, color: i === words.length - 1 ? "#FFD400" : "white" }}>
                {w}
              </span>
            );
          })}
        </div>
        {sub ? <div style={{ fontFamily: BODY, fontWeight: 700, fontSize: 28 * u, color: "#A1A1AA" }}>{sub}</div> : null}
      </AbsoluteFill>
    </>
  );
};

const SCENES: Record<BRollKind, React.FC<BRollSpec>> = {
  grid: Grid,
  planet: Planet,
  game: Game,
  paper: Paper,
  three: Three,
  counter: Counter,
  bits: Bits,
  blackhole: BlackHole,
  pixels: Pixels,
  doubleslit: DoubleSlit,
  brain: Brain,
  quote: Quote,
};

// Cutaway wrapper: zoom-blur in, slow push, fade/zoom out
export const Cutaway: React.FC<{ spec: BRollSpec }> = ({ spec }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const dur = Math.round(spec.durSec * fps);
  const T = 9;
  const inP = interpolate(frame, [0, T], [0, 1], { extrapolateRight: "clamp" });
  const outP = interpolate(frame, [dur - T, dur], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const scale = 1.18 - 0.18 * inP + 0.12 * outP;
  const blur = (1 - inP) * 14 + outP * 14;
  const opacity = Math.min(inP * 1.4, 1 - outP);
  const Scene = SCENES[spec.kind];
  return (
    <AbsoluteFill style={{ opacity, transform: `scale(${scale})`, filter: blur > 0.3 ? `blur(${blur}px)` : undefined }}>
      <Push dur={dur}>
        <Scene {...spec} />
      </Push>
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at center, rgba(0,0,0,0) 55%, rgba(0,0,0,0.6) 100%)" }} />
    </AbsoluteFill>
  );
};

// Light-leak flash on every transition (reference: white/warm flash between shots)
export const Flash: React.FC = () => {
  const frame = useCurrentFrame();
  const o = interpolate(frame, [0, 3, 10], [0, 0.75, 0], { extrapolateRight: "clamp" });
  return (
    <AbsoluteFill
      style={{
        opacity: o,
        background: "radial-gradient(ellipse at 70% 30%, rgba(255,240,210,1) 0%, rgba(255,190,120,0.7) 40%, rgba(255,160,80,0) 75%)",
        mixBlendMode: "screen",
      }}
    />
  );
};
