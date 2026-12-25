"""Channel art pictures: python3 brand.py <names>. Text is added afterwards, never by the picture tool."""
import subprocess,sys
from concurrent.futures import ThreadPoolExecutor
R=[('336809ea-5297-466a-9066-cd3851fa2560',"NOPALITO, the grey hairless dog"),
('f46fd397-9885-49a8-a6d0-ff7e12ac9d86',"CANELITA, the tiny tan Chihuahua with the pink bow and the pink woven rebozo around her shoulders; plain tan forehead with no mark"),
('b09f6ee5-1647-41f2-b69e-75a71275e048',"PILONCITO, the brown kitten with two small round tan spots above his eyes and plain brown cheeks"),
('08f2262a-7646-4215-bb85-49ee09c9816d',"TAMALIN, the golden sausage dog in the turquoise zigzag vest (without the bread)")]
LOOK='fc966b16-1136-40a9-99f3-9a0681b8b06f'
RANCH="a cheerful Mexican rancho at sunrise: a warm adobe ranch house with a red tile roof, rustic wooden fence, agave and nopal plants, pots of marigolds and bougainvillea, soft green hills, golden sun"
FULL="The picture fills the whole square to every corner: no circle, no frame, no white border. "
A={
'avatar-a3':('1:1',FULL+f"The four friends squeezed close together in one happy group hug, faces big in the middle, looking at the camera with bright joyful smiles: Piloncito in front at the lower center, Canelita right behind him in the middle top, Nopalito on the left, Tamalin on the right. Every face and ear complete, with a clear margin of background on all sides, nothing important in the corners. Background: {RANCH}, simple and softly blurred, the round golden sun glowing behind Canelita's head."),
'avatar-b3':('1:1',FULL+"The four friends peek over the top rail of a rustic wooden ranch fence, side by side and tightly together, overlapping a little, front paws on the rail, big friendly open smiles: from left to right Nopalito, Canelita, Piloncito, Tamalin. All faces and ears complete, the group centered with a wide margin of background left, right and above. Background: clear turquoise morning sky, a large round golden sun behind them, soft green ranch hills, agaves and marigolds."),
'banner-a3':('16:9',f"The four friends stand tightly side by side behind ONE very long, wide, thick, completely BLANK light wooden plank of a ranch fence that runs across the whole picture. Only their heads and shoulders show above the plank, front paws resting on its top edge, big happy smiles at the camera: from left to right Nopalito, Canelita, Piloncito, Tamalin. The group is in the center and takes only half of the picture width; all heads are about the same height. The plank is as tall as a head, smooth and empty, no writing, nothing hanging over it; below it there is only grass and flowers. Background: {RANCH}, colorful papel picado high above."),
}
def go(k):
    ar,act=A[k]; p="".join(f"Image {i+1} is a finished film picture of {t}. " for i,(_,t) in enumerate(R))
    p+=f"Image 5 is a film picture of all four together, showing their sizes. Copy each animal from these pictures exactly: same face, fur, markings, eye style, clothes and 3D film rendering. Change only the pose and the place. SCENE: {act} STYLE: Nearly photorealistic 3D animation, like computer-generated talking animals in a live-action family film. Realistic skin, fur and whiskers, real handmade cloth, gentle readable expressions. No drawn outlines. Bright, cheerful, vibrant colors, soft golden light. Characters match their sheets exactly: same clothes, markings and proportions. Exactly four animals: three dogs and one cat, each character only once. No hats, no people, no text, letters, logos or watermark."
    a=['higgsfield','generate','create','nano_banana_2','--aspect_ratio',ar,'--resolution','2k','--json','--prompt',p]
    for i,_ in R: a+=['--image',i]
    a+=['--image',LOOK]
    r=subprocess.run(a,capture_output=True,text=True); open(k+'.job','w').write(r.stdout); return k,r.stdout.strip() or r.stderr[-300:]
if __name__=='__main__':
    with ThreadPoolExecutor(3) as e:
        for r in e.map(go,sys.argv[1:] or A): print(*r)
