import sys,glob
from PIL import Image
out=sys.argv[1];fs=sorted(glob.glob('charts/*.png'))
for i in range(0,len(fs),4):
    im=[Image.open(f).convert('RGB') for f in fs[i:i+4]]
    for x in im: x.thumbnail((1100,900))
    S=Image.new('RGB',(2220,1820),'white')
    for k,x in enumerate(im): S.paste(x,((k%2)*1110,(k//2)*910))
    S.save(f'{out}/sheet{i//4}.png')
