import { Composition } from "remotion";
import { MyComposition } from "./Composition";
import { Reel, calculateReelMetadata, reelDefaults } from "./Reel";
import { Part1, calculatePart1Metadata, part1Defaults } from "./Part1";
import { part1FullDefaults } from "./part1Full";
import { LottieTest } from "./LottieTest";
import { DocKitDemo } from "./DocKitDemo";
import { ActorTest } from "./ActorTest";
import { V1208, V1208Sheet, calculateV1208Metadata } from "./V1208";
import { Test3, calculateTest3Metadata } from "./Test3";
import { V1210, V1210_DUR, V1210_FPS } from "./V1210";
import v1210Caps from "../public/a-roll/v1210/combined.captions.json";
import { V1211, V1211_DUR, V1211_FPS } from "./V1211";
import { V1212, V1212_DUR, V1212_FPS } from "./V1212";
import { V1213, V1213_DUR, V1213_FPS } from "./V1213";
import { V1214, V1214_DUR, V1214_FPS } from "./V1214";
import { V1215, V1215_DUR, V1215_FPS } from "./V1215";
import { V1216, V1216_DUR, V1216_FPS } from "./V1216";
import { V1217, V1217_DUR, V1217_FPS } from "./V1217";
import { V1218, V1218_DUR, V1218_FPS } from "./V1218";
import { V1219, V1219_DUR, V1219_FPS } from "./V1219";
import { V1220, V1220_DUR, V1220_FPS } from "./V1220";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <MyComposition />
      <Composition id="V1211" component={V1211} width={1280} height={720} fps={V1211_FPS} durationInFrames={V1211_DUR} />
      <Composition id="V1212" component={V1212} width={1280} height={720} fps={V1212_FPS} durationInFrames={V1212_DUR} />
      <Composition id="V1213" component={V1213} width={1280} height={720} fps={V1213_FPS} durationInFrames={V1213_DUR} />
      <Composition id="V1215" component={V1215} width={1280} height={720} fps={V1215_FPS} durationInFrames={V1215_DUR} />
      <Composition id="V1216" component={V1216} width={1280} height={720} fps={V1216_FPS} durationInFrames={V1216_DUR} />
      <Composition id="V1217" component={V1217} width={1280} height={720} fps={V1217_FPS} durationInFrames={V1217_DUR} />
      <Composition id="V1218" component={V1218} width={1280} height={720} fps={V1218_FPS} durationInFrames={V1218_DUR} />
      <Composition id="V1219" component={V1219} width={1280} height={720} fps={V1219_FPS} durationInFrames={V1219_DUR} />
      <Composition id="V1220" component={V1220} width={1280} height={720} fps={V1220_FPS} durationInFrames={V1220_DUR} />
      <Composition id="V1214" component={V1214} width={1280} height={720} fps={V1214_FPS} durationInFrames={V1214_DUR} />
      <Composition id="V1210" component={V1210} width={1280} height={720} fps={V1210_FPS} durationInFrames={V1210_DUR} defaultProps={{ captions: v1210Caps.captions }} />
      <Composition id="V1208Sheet" component={V1208Sheet} width={1280} height={720} fps={30} durationInFrames={79} />
      <Composition id="V1208" component={V1208} width={1280} height={720} fps={30} durationInFrames={16590} defaultProps={{}} calculateMetadata={calculateV1208Metadata} />
      <Composition id="ActorTest" component={ActorTest} width={1280} height={720} fps={30} durationInFrames={1080} />
      <Composition id="DocKitDemo" component={DocKitDemo} width={1280} height={720} fps={30} durationInFrames={595} />
      <Composition id="Test3" component={Test3} width={1280} height={720} fps={24} durationInFrames={452} defaultProps={{}} calculateMetadata={calculateTest3Metadata} />
      <Composition id="LottieTest" component={LottieTest} width={1280} height={720} fps={30} durationInFrames={60} />
      <Composition
        id="Part1"
        component={Part1}
        width={1280}
        height={720}
        fps={30}
        durationInFrames={900}
        defaultProps={part1Defaults}
        calculateMetadata={calculatePart1Metadata}
      />
      <Composition
        id="Part1Full"
        component={Part1}
        width={1280}
        height={720}
        fps={30}
        durationInFrames={900}
        defaultProps={part1FullDefaults}
        calculateMetadata={calculatePart1Metadata}
      />
      <Composition
        id="Reel"
        component={Reel}
        width={1080}
        height={1920}
        fps={30}
        durationInFrames={300}
        defaultProps={reelDefaults}
        calculateMetadata={calculateReelMetadata}
      />
    </>
  );
};
