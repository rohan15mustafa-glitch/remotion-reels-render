import { Composition } from "remotion";
import { V1224, V1224_DUR, V1224_FPS } from "./V1224";
import { V1225, V1225_DUR, V1225_FPS } from "./V1225";
import { V1226, V1226_DUR, V1226_FPS } from "./V1226";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition id="V1224" component={V1224} width={1280} height={720} fps={V1224_FPS} durationInFrames={V1224_DUR} />
      <Composition id="V1225" component={V1225} width={1280} height={720} fps={V1225_FPS} durationInFrames={V1225_DUR} />
      <Composition id="V1226" component={V1226} width={1280} height={720} fps={V1226_FPS} durationInFrames={V1226_DUR} />
    </>
  );
};
