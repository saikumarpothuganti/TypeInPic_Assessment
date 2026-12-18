from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import reportlab, json
out=Path(__file__).resolve().parent/'fixtures'
out.mkdir(exist_ok=True)
fontpath=Path(reportlab.__file__).parent/'fonts'/'VeraBd.ttf'
font=ImageFont.truetype(str(fontpath),60)
small=ImageFont.truetype(str(fontpath),32)
im=Image.new('RGB',(1200,800),'#f2e9d4')
d=ImageDraw.Draw(im)
d.rectangle((40,40,1160,760),outline='#49605e',width=4)
d.text((100,150),'SUMMER SALE',font=font,fill='#183f39')
d.text((100,300),'50% OFF',font=font,fill='#183f39')
d.text((100,620),'STORE 12',font=small,fill='#183f39')
im.save(out/'clean-poster.png')
im=Image.new('RGB',(1200,800),'#d7c4a6')
d=ImageDraw.Draw(im)
for y in range(0,800,12): d.line((0,y,1200,y),fill='#cfbb9c',width=1)
layer=Image.new('RGBA',(650,180),(0,0,0,0))
d=ImageDraw.Draw(layer)
d.text((10,0),'CAFÉ NO. 12',font=font,fill='#493528')
d.text((10,85),'OPEN 09:00',font=small,fill='#493528')
rot=layer.rotate(12,expand=True,resample=Image.Resampling.BICUBIC)
im.paste(rot,(220,210),rot)
im.save(out/'rotated-cafe.png')
(out/'ground-truth.json').write_text(json.dumps({'font':'Bitstream Vera Sans Bold','clean-poster.png':['SUMMER SALE','50% OFF','STORE 12'],'rotated-cafe.png':{'text':['CAFÉ NO. 12','OPEN 09:00'],'rotationDegrees':12}},ensure_ascii=False,indent=2),encoding='utf-8')
