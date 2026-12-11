import { Lottie, LottieAnimationData } from "@remotion/lottie";
import { useEffect, useState } from "react";
import { cancelRender, continueRender, delayRender, staticFile } from "remotion";

// public/lottie/ folder ki kisi bhi LottieFiles .json animation ko chalata hai.
// Use: <LottieClip file="lottie/globe.json" style={{width: 400}} loop />
export const LottieClip: React.FC<{
  file: string;
  loop?: boolean;
  playbackRate?: number;
  style?: React.CSSProperties;
}> = ({ file, loop = true, playbackRate = 1, style }) => {
  const [handle] = useState(() => delayRender(`lottie ${file}`));
  const [data, setData] = useState<LottieAnimationData | null>(null);

  useEffect(() => {
    fetch(staticFile(file))
      .then((r) => r.json())
      .then((json) => {
        setData(json);
        continueRender(handle);
      })
      .catch((err) => cancelRender(err));
  }, [file, handle]);

  if (!data) return null;
  return (
    <Lottie
      animationData={data}
      loop={loop}
      playbackRate={playbackRate}
      style={style}
    />
  );
};
