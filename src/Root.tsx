import { Composition } from "remotion";
import { V1220, V1220_DUR, V1220_FPS } from "./V1220";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition id="V1220" component={V1220} width={1280} height={720} fps={V1220_FPS} durationInFrames={V1220_DUR} />
    </>
  );
};
