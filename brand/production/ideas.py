"""Three 3D sign styles on the finished banner: python3 ideas.py; then ideas.py place"""
import subprocess,json,sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFilter
K=" The words must read exactly 'Patitas Del Rancho', spelled correctly, on one single line, in the same place on the upper half of the sign directly under the paws, about the same height as now, with all letters fully on the wood and at least a little bare wood left and right. Nothing may be written or added anywhere else. Keep the four animals, their paws, the outer shape and size of the wooden sign, the fence, flowers, house and framing exactly the same. An original design, not any existing logo."
S={'fiesta':"Edit image 1. Change ONLY the lettering on the wooden sign into very deep, chunky, playful three-dimensional block letters with thick solid sides, standing far out from the wood like a festive toy-shop sign. Each letter has a different bright solid color in the order of Mexican papel picado: hot pink, orange, sunny yellow, turquoise, green, purple, repeating; the sides of each letter are a darker tone of its own color. Smooth painted wood with soft highlights from the warm sun at the upper right and strong clear shadows on the sign."+K,
'rustic':"Edit image 1. Change ONLY the lettering on the wooden sign into hand-carved rustic ranch letters: thick slab-serif western wooden letters, dark reddish-brown painted faces with slightly worn edges, a raised thick cream outline layer behind them, mounted in two visible layers on the wood, with fine wood grain, small nail heads and deep shadows. The sign's wood itself gets a slightly richer, weathered plank texture and a thin carved border line."+K,
'gold':"Edit image 1. Change ONLY the lettering on the wooden sign into elegant thick rounded golden metal letters, polished with bright warm reflections and beveled edges, standing off the wood on hidden mounts, with a soft warm amber light glowing from behind every letter onto the wood, like a backlit sign at sunrise. The wood of the sign is stained a darker rich brown so the gold letters stand out very clearly."+K}
def go(k):
    r=subprocess.run(['higgsfield','generate','create','nano_banana_2','--aspect_ratio','16:9','--resolution','2k','--json','--image',U,'--prompt',S[k]],capture_output=True,text=True); open(f'sign-{k}.job','w').write(r.stdout); return k,r.stdout.strip() or r.stderr[-200:]
if sys.argv[1:]!=['place']:
    U=json.loads(subprocess.run(['higgsfield','upload','create','sign-in.png','--json'],capture_output=True,text=True).stdout)['id']
    with ThreadPoolExecutor(3) as e:
        for r in e.map(go,S): print(*r)
