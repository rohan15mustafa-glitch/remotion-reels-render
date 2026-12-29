import { Composition } from "remotion";
import { V1221, V1221_DUR, V1221_FPS } from "./V1221";
import { V1222, V1222_DUR, V1222_FPS } from "./V1222";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition id="V1221" component={V1221} width={1280} height={720} fps={V1221_FPS} durationInFrames={V1221_DUR} />
      <Composition id="V1222" component={V1222} width={1280} height={720} fps={V1222_FPS} durationInFrames={V1222_DUR} />
    </>
  );
};
