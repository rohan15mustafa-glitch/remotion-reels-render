"""Har harkat ki file. LIST = sab ke naam. Nayi harkat: nayi file + yahan naam (kabhi delete nahi)."""
from ..core.pose import mix, add, mirror
from . import blink
from . import gaze
from . import breathe
from . import idle
from . import talk
from . import nod
from . import shake_head
from . import head_tilt
from . import look_at
from . import look_back
from . import hand_raise
from . import point
from . import wave
from . import gesture_talk
from . import hands_up
from . import cover_mouth
from . import cover_face
from . import hug_self
from . import reach
from . import knock
from . import phone_ear
from . import grab
from . import tremble
from . import flinch
from . import recoil
from . import freeze
from . import scream
from . import cry
from . import shock
from . import anger
from . import faint
from . import fall_back
from . import walk
from . import run
from . import sneak
from . import approach
from . import walk_away
from . import sit_down
from . import kneel
from . import crawl
from . import quadruped
from . import turn_around
from . import enter
from . import ghost_float
from . import ghost_glide
from . import ghost_twitch
from . import ghost_head_wrong
from . import peek
from . import lunge
from . import ceiling
from . import dragged
from . import hair_spring
from . import run_front
from . import walk_front
LIST = ['blink', 'gaze', 'breathe', 'idle', 'talk', 'nod', 'shake_head', 'head_tilt', 'look_at', 'look_back', 'hand_raise', 'point', 'wave', 'gesture_talk', 'hands_up', 'cover_mouth', 'cover_face', 'hug_self', 'reach', 'knock', 'phone_ear', 'grab', 'tremble', 'flinch', 'recoil', 'freeze', 'scream', 'cry', 'shock', 'anger', 'faint', 'fall_back', 'walk', 'run', 'sneak', 'approach', 'walk_away', 'sit_down', 'kneel', 'crawl', 'quadruped', 'turn_around', 'enter', 'ghost_float', 'ghost_glide', 'ghost_twitch', 'ghost_head_wrong', 'peek', 'lunge', 'ceiling', 'dragged', 'hair_spring', 'run_front', 'walk_front']

def catalog():
    """har harkat aur us ka kaam"""
    import importlib
    return {n: (importlib.import_module(__name__ + "." + n).__doc__ or "").strip() for n in LIST}
