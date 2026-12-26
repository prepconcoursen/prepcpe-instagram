import sys,os
from PIL import Image
for d in sys.argv[1:]:
    ims=[Image.open(f"{d}/0{i}.jpg").resize((270,338)) for i in range(1,9)]
    W=Image.new("RGB",(270*4,338*2),"white")
    for i,im in enumerate(ims): W.paste(im,((i%4)*270,(i//4)*338))
    W.save(f"{d}/planche.jpg",quality=85)
