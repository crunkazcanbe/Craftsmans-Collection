"""Craftsman's Collection asset generator: python3 tools/gen.py"""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
import art, paint
art.roofs(); art.windows(); art.misc(); art.holidays()
PAINTINGS = paint.paintings()
from PIL import Image
icon = Image.open(os.path.join(art.OUT, 'painting', 'meadow_1x1_1.png')).convert('RGBA')
os.makedirs(os.path.join(art.OUT, 'items'), exist_ok=True); icon.save(os.path.join(art.OUT, 'items', 'painting.png'))
import core
import s_roofs, s_windows, s_bridges, s_stairs, s_lights, s_furniture, s_holidays
core._write('models/item/painting.json', {'parent': 'item/generated', 'textures': {'layer0': 'craftsman:items/painting'}})
core.add_recipe('painting', None, [core.I('painting'), core.I('paper')], 1, shapeless=True)
core.flush(PAINTINGS)
from collections import Counter
print(Counter(b['tab'] for b in core.BLOCKS))
