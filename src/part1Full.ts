import plan from "./part1Tight.json";
import type { BRollSpec } from "./BRoll";
import type { Part1Props } from "./Part1";

// Poori "part no 1" video: saaf awaaz par silence cut, purana music hata kar,
// Roman Urdu captions, 2D animated b-roll, light-flash transitions, original ambient music.
// Timeline: make_timeline.py -> part1Tight.json

// Har ~5 sec se pehle zoom na badle (smooth punch-ins)
const punchIns: number[] = [];
for (const s of plan.starts.slice(1)) {
  if (!punchIns.length || s - punchIns[punchIns.length - 1] >= 5) punchIns.push(s);
}

export const part1FullDefaults: Part1Props = {
  video: "a-roll/part1-tight.mp4",
  captionsFile: "a-roll/part1-tight.captions.json",
  voice: "a-roll/part1-tight.vocals.wav",
  music: "music/ambient-original.wav", // YouTube Studio track daalo to yahan uska path likho
  musicVolume: 0.1,
  punchIns,
  broll: plan.broll as BRollSpec[],
  pops: plan.pops,
  keywords: [
    { word: "simulation", color: "#FFD400" },
    { word: "simulations", color: "#FFD400" },
    { word: "computer", color: "#FFD400" },
    { word: "advanced", color: "#FFD400" },
    { word: "system", color: "#FFD400" },
    { word: "information", color: "#FFD400" },
    { word: "consciousness", color: "#4DD0FF" },
    { word: "universe", color: "#4DD0FF" },
    { word: "reality", color: "#4DD0FF" },
    { word: "duniya", color: "#4DD0FF" },
    { word: "quantum", color: "#4DD0FF" },
    { word: "bostrom", color: "#FFD400" },
    { word: "haqeeqat", color: "#FF4D4D" },
    { word: "khatra", color: "#FF4D4D" },
    { word: "tabah", color: "#FF4D4D" },
  ],
};
