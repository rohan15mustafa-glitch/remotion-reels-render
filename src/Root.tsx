import { Composition } from "remotion";
import { V1220, V1220_DUR, V1220_FPS } from "./V1220";
import { V1221, V1221_DUR, V1221_FPS } from "./V1221";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition id="V1220" component={V1220} width={1280} height={720} fps={V1220_FPS} durationInFrames={V1220_DUR} />
      <Composition id="V1221" component={V1221} width={1280} height={720} fps={V1221_FPS} durationInFrames={V1221_DUR} />
    </>
  );
};
