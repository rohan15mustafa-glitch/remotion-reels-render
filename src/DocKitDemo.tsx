import React from "react";
import { AbsoluteFill } from "remotion";
import { TransitionSeries, linearTiming } from "@remotion/transitions";
import { fade } from "@remotion/transitions/fade";
import { slide } from "@remotion/transitions/slide";
import { wipe } from "@remotion/transitions/wipe";
import { BarChart, BigStat, Callout, ChapterCard, Cutout, HighlightQuote, LowerThird, MapScene, Paper, Timeline, Versus } from "./DocKit";
import { Boy } from "./Scenes2D";

// Sab naye documentary tools ek saath — test ke liye (har scene 2.5 s).
const D = 75;
const T = 10;

const ScientistIntro: React.FC = () => (
  <Paper color="#DCE9D5">
    <AbsoluteFill style={{ justifyContent: "center", alignItems: "center" }}>
      <Cutout>
        <svg viewBox="0 0 400 400" width={400} height={400}>
          <rect x={60} y={40} width={280} height={180} rx={10} fill="#BFD9E8" stroke="#2A1A12" strokeWidth={4} />
          <Boy x={200} y={360} s={1.1} expr="happy" arms="down" />
        </svg>
      </Cutout>
    </AbsoluteFill>
    <LowerThird name="NICK BOSTROM" role="Philosopher, Oxford" year="2003" />
  </Paper>
);

const CalloutDemo: React.FC = () => (
  <Paper color="#F6DDB0">
    <svg viewBox="0 0 1280 720" style={{ position: "absolute", inset: 0 }}>
      <Boy x={560} y={560} s={1.3} expr="curious" />
    </svg>
    <Callout x={560} y={320} r={80} label="YE HO TUM" side="right" />
  </Paper>
);

export const DocKitDemo: React.FC = () => (
  <TransitionSeries>
    <TransitionSeries.Sequence durationInFrames={D}>
      <ChapterCard num={1} title="KYA HUM SIMULATION MEIN HAIN?" />
    </TransitionSeries.Sequence>
    <TransitionSeries.Transition presentation={fade()} timing={linearTiming({ durationInFrames: T })} />
    <TransitionSeries.Sequence durationInFrames={D}>
      <MapScene center={[70, 30]} zoomFrom={1.2} zoomTo={4} highlight={["Pakistan"]} pins={[{ lon: 74.3, lat: 31.5, label: "LAHORE" }, { lon: 67.0, lat: 24.9, label: "KARACHI" }]} route={[[74.3, 31.5], [67.0, 24.9]]} title="PAKISTAN" />
    </TransitionSeries.Sequence>
    <TransitionSeries.Transition presentation={slide({ direction: "from-right" })} timing={linearTiming({ durationInFrames: T })} />
    <TransitionSeries.Sequence durationInFrames={D}>
      <ScientistIntro />
    </TransitionSeries.Sequence>
    <TransitionSeries.Transition presentation={wipe({ direction: "from-left" })} timing={linearTiming({ durationInFrames: T })} />
    <TransitionSeries.Sequence durationInFrames={D}>
      <Timeline title="SIMULATION THEORY" items={[{ year: "1999", label: "The Matrix" }, { year: "2003", label: "Bostrom paper" }, { year: "2012", label: "Lattice test" }, { year: "2026", label: "Aaj" }]} active={2} />
    </TransitionSeries.Sequence>
    <TransitionSeries.Transition presentation={fade()} timing={linearTiming({ durationInFrames: T })} />
    <TransitionSeries.Sequence durationInFrames={D}>
      <HighlightQuote text="We are almost certainly living in a computer simulation." highlight={["certainly", "simulation"]} source="Nick Bostrom, 2003" />
    </TransitionSeries.Sequence>
    <TransitionSeries.Transition presentation={slide({ direction: "from-bottom" })} timing={linearTiming({ durationInFrames: T })} />
    <TransitionSeries.Sequence durationInFrames={D}>
      <BarChart title="COMPUTER KI TAQAT (FLOPS)" bars={[{ label: "1990", value: 1 }, { label: "2005", value: 30 }, { label: "2015", value: 120 }, { label: "2026", value: 900 }]} />
    </TransitionSeries.Sequence>
    <TransitionSeries.Transition presentation={fade()} timing={linearTiming({ durationInFrames: T })} />
    <TransitionSeries.Sequence durationInFrames={D}>
      <Versus left={{ title: "HAQEEQAT", sub: "Asli duniya" }} right={{ title: "SIMULATION", sub: "Computer program" }} />
    </TransitionSeries.Sequence>
    <TransitionSeries.Transition presentation={wipe({ direction: "from-top" })} timing={linearTiming({ durationInFrames: T })} />
    <TransitionSeries.Sequence durationInFrames={D}>
      <BigStat value={1000000000} label="Simulated duniyaein?" />
    </TransitionSeries.Sequence>
    <TransitionSeries.Transition presentation={fade()} timing={linearTiming({ durationInFrames: T })} />
    <TransitionSeries.Sequence durationInFrames={D}>
      <CalloutDemo />
    </TransitionSeries.Sequence>
  </TransitionSeries>
);
