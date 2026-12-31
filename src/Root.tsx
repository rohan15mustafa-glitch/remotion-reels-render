import { Composition } from "remotion";
import { V1221, V1221_DUR, V1221_FPS } from "./V1221";
import { V1222, V1222_DUR, V1222_FPS } from "./V1222";
import { V1223, V1223_DUR, V1223_FPS } from "./V1223";
import { V1224, V1224_DUR, V1224_FPS } from "./V1224";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition id="V1221" component={V1221} width={1280} height={720} fps={V1221_FPS} durationInFrames={V1221_DUR} />
      <Composition id="V1222" component={V1222} width={1280} height={720} fps={V1222_FPS} durationInFrames={V1222_DUR} />
      <Composition id="V1223" component={V1223} width={1280} height={720} fps={V1223_FPS} durationInFrames={V1223_DUR} />
      <Composition id="V1224" component={V1224} width={1280} height={720} fps={V1224_FPS} durationInFrames={V1224_DUR} />
    </>
  );
};
