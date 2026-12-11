import React from "react";
import { AbsoluteFill, Sequence } from "remotion";
import { AstroScene, type AstroKind } from "./Astro";
export const KINDS: AstroKind[] = ["moonstop", "moonbreak", "approach", "orbit", "bary", "ellipse", "wobble", "away", "bulge", "newton", "throw", "laser", "seesaw", "tug", "ant", "volcano", "tide", "seasky"];
export const ActorTest: React.FC = () => (
  <AbsoluteFill>
    {KINDS.map((k, i) => (
      <Sequence key={k} from={i * 60} durationInFrames={60}>
        <AstroScene spec={{ kind: k, label: k.toUpperCase(), phase: k === "orbit" ? 0.5 : undefined }} />
      </Sequence>
    ))}
  </AbsoluteFill>
);
