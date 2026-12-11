import { Video } from "@remotion/media";
import { createTikTokStyleCaptions, type Caption } from "@remotion/captions";
import {
  AbsoluteFill,
  CalculateMetadataFunction,
  Sequence,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";

// Reference reels jaisa layout: upar graphics, neeche speaker, center mein 1-3 word captions.
export type ReelProps = {
  video: string; // public/ ke andar path, e.g. "a-roll/clip.mp4"
  captionsFile: string; // transcribe.py ka output, e.g. "a-roll/clip.captions.json"
  keywords: { word: string; color: string }[]; // in words ko caption mein rang do
  cards: { fromSec: number; toSec: number; title: string; emoji: string }[]; // upar wale graphics
  captions?: Caption[];
};

export const reelDefaults: ReelProps = {
  video: "a-roll/sample.mp4",
  captionsFile: "a-roll/sample.captions.json",
  keywords: [
    { word: "AI", color: "#22C55E" },
    { word: "silence", color: "#EF4444" },
  ],
  cards: [
    { fromSec: 0, toSec: 3, title: "Welcome!", emoji: "👋" },
    { fromSec: 3, toSec: 9, title: "AI video editor", emoji: "🤖" },
    { fromSec: 9, toSec: 16, title: "Thanks for watching", emoji: "🙏" },
  ],
};

export const calculateReelMetadata: CalculateMetadataFunction<ReelProps> = async ({ props }) => {
  const data = await fetch(staticFile(props.captionsFile)).then((r) => r.json());
  return {
    durationInFrames: Math.ceil((data.durationMs / 1000) * 30),
    props: { ...props, captions: data.captions as Caption[] },
  };
};

const Card: React.FC<{ title: string; emoji: string }> = ({ title, emoji }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const pop = spring({ frame, fps, config: { damping: 12 } });
  return (
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", gap: 30 }}>
      <div style={{ fontSize: 220, transform: `scale(${pop}) rotate(${(1 - pop) * -20}deg)` }}>{emoji}</div>
      <div
        style={{
          fontFamily: "Arial Black, Arial, sans-serif",
          fontSize: 78,
          color: "white",
          textAlign: "center",
          padding: "0 60px",
          opacity: pop,
          transform: `translateY(${(1 - pop) * 60}px)`,
        }}
      >
        {title}
      </div>
    </AbsoluteFill>
  );
};

const CaptionPage: React.FC<{ tokens: { text: string; fromMs: number; toMs: number }[]; keywords: ReelProps["keywords"] }> = ({
  tokens,
  keywords,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const nowMs = (frame / fps) * 1000 + (tokens[0]?.fromMs ?? 0);
  const pop = interpolate(spring({ frame, fps, config: { damping: 14 } }), [0, 1], [0.7, 1]);
  return (
    <AbsoluteFill style={{ justifyContent: "center", alignItems: "center" }}>
      <div
        style={{
          fontFamily: "Arial Black, Arial, sans-serif",
          fontSize: 84,
          textAlign: "center",
          transform: `scale(${pop})`,
          WebkitTextStroke: "10px black",
          paintOrder: "stroke",
          whiteSpace: "pre",
        }}
      >
        {tokens.map((t, i) => {
          const clean = t.text.trim().replace(/[.,!?]/g, "").toLowerCase();
          const kw = keywords.find((k) => k.word.toLowerCase() === clean);
          const active = nowMs >= t.fromMs && nowMs < t.toMs;
          return (
            <span key={i} style={{ color: kw ? kw.color : active ? "#FFD400" : "white" }}>
              {t.text}
            </span>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

export const Reel: React.FC<ReelProps> = ({ video, captions = [], keywords, cards }) => {
  const { fps } = useVideoConfig();
  const { pages } = createTikTokStyleCaptions({ captions, combineTokensWithinMilliseconds: 600 });
  return (
    <AbsoluteFill style={{ backgroundColor: "#0B0B12" }}>
      {/* Upar: graphics */}
      <AbsoluteFill style={{ height: "50%", background: "linear-gradient(160deg,#1E1B4B,#0B0B12)" }}>
        {cards.map((c, i) => (
          <Sequence key={i} from={Math.round(c.fromSec * fps)} durationInFrames={Math.round((c.toSec - c.fromSec) * fps)} layout="none">
            <AbsoluteFill style={{ height: "100%" }}>
              <Card title={c.title} emoji={c.emoji} />
            </AbsoluteFill>
          </Sequence>
        ))}
      </AbsoluteFill>
      {/* Neeche: speaker */}
      <AbsoluteFill style={{ top: "50%", height: "50%", overflow: "hidden" }}>
        <Video src={staticFile(video)} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
      </AbsoluteFill>
      {/* Center: captions */}
      {pages.map((p, i) => {
        const next = pages[i + 1]?.startMs ?? p.startMs + p.durationMs;
        return (
          <Sequence key={i} from={Math.round((p.startMs / 1000) * fps)} durationInFrames={Math.max(1, Math.round(((next - p.startMs) / 1000) * fps))}>
            <CaptionPage tokens={p.tokens} keywords={keywords} />
          </Sequence>
        );
      })}
    </AbsoluteFill>
  );
};
