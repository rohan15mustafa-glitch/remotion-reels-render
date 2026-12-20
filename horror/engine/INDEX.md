# ENGINE LIBRARY (user ka hukm, 2026-12-20)
QANOON
1. Har horror video se PEHLE yeh poori list parho aur jo file us video mein lag sakti ho lagao.
2. Yahan ki koi file KABHI delete nahi. "Fazool files hatao" mein bhi yeh folder aham hai, mat chhuo.
3. Nayi zaroorat (peeche se haath, nakhun, daurna, girna) = nayi file banao, yahan ek line likho.
4. Kami mile to usi file ko behtar karo, naya juggar shots.py mein mat likho.
5. `python check.py <kirdar>` FAIL ho to render nahi.
6. Chehra/jism khenchna mana. Tukre poore ghoomte hain, jor kapre ke neeche, taangein har frame nayi.

| File | Kaam | Haal |
|---|---|---|
| core.py | buniyadi auzaar | azmaya |
| foot.py | eri, talwa, panja; zameen par 0 px phisalna | azmaya |
| walk.py | taang, ghutna, shikan | azmaya |
| hands.py | baazu jhoolna, kaanpna | jhoolna azmaya, kaanpna nahi |
| eyes.py | palak, nazar, darr ki putli (side chehra) | palak azmayi |
| mouth.py | bolna (side chehra) | sirf still dekha, aawaz ke saath nahi |
| body.py | golai, motai, daman, saans | golai + daman azmaye; motai, saans nahi |
| light.py | background se roshni, rang, simt | azmaya (andheri gali) |
| visual.py | paon ka saya, zameen ka saya, kinare, daana | azmaya |
| check.py | phisalna, alag tukre, gulabi dhabba, roshni | azmaya |
| kirdar.py | sab jor kar kirdar. naya = kirdar/<naam>.png + .json (pehle prep.py) | azmaya (sameer) |
| demo.py | `sheet`, `still <bg> <sec..>`, `shot <bg> <sec> <out>` | azmaya |

Chalna faasle se: `ph = faasla / (foot.STRIDE * scale)`. Is ke ilawa kirdar ko kabhi mat sarkao.
Raftaar: ~1 sec fi frame 1080p par, is liye lambi video sirf GitHub par.

## BAQI (abhi nahi bana)
daurna, rukna aur khara hona, saamne/peeth wali chaal, aurat ke lambe kapre, bhoot ki chaal, jora engine (shots.py) mein jorna, haath se cheez pakarna.
