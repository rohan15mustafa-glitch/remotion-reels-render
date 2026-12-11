import { AbsoluteFill } from "remotion";
import { LottieClip } from "./LottieClip";

export const LottieTest: React.FC = () => (
  <AbsoluteFill style={{ background: "#1b1b1b", justifyContent: "center", alignItems: "center" }}>
    <LottieClip file="lottie/test-pulse.json" style={{ width: 400, height: 400 }} />
  </AbsoluteFill>
);
