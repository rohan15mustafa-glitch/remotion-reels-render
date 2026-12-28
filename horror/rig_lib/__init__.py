"""rig_lib: har horror video ki LAZMI harkat library (user ka hukm 2026-12-28).
Kirdar = hisson (sar, dhar, bazu, haath, taang, pair) ki layers + jor (pivot). Harkat = har py file ek kaam.
Koi warp/laher nahi: har hissa RIGID ghoomta/khisakta hai (Step 4A).

    from rig_lib import Puppet, motions as M, camera as CM, light as LT, fx as FX, edit as ED
    p = Puppet.load("rig_lib/chars/nargis/rig.json")
    pose = M.mix(t, M.breathe.pose(t), M.blink.pose(t), M.talk.pose(t, lip=v), M.hand_raise.pose(t, t0=2, side="r"))
    frame = p.draw(frame, pose, x=960, y=780, h=620)

Nayi harkat chahiye? motions/ mein nayi file (pose(t, **kw) -> dict) aur motions/__init__.py ki LIST mein naam. Kabhi delete nahi, sirf jodo.
"""
from .core.puppet import Puppet
from .core import ease, pose as P, ik, timeline
from . import motions, camera, light, fx, edit
