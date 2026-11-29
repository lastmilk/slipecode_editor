from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

src = Path('/workspace/work/slipe-rendered')
font = ImageFont.truetype('/usr/share/fonts/opentype/noto-cjk-otf/NotoSansCJKsc-Bold.otf', 24)
for group in range(3):
    sheet = Image.new('RGB', (1640, 1470), '#e9e7e2')
    draw = ImageDraw.Draw(sheet)
    for j in range(6):
        idx = group * 6 + j + 1
        im = Image.open(src / f'slide-{idx:02d}.png').convert('RGB')
        im.thumbnail((800, 450))
        col, row = j % 2, j // 2
        x = 10 + col * 815
        y = 10 + row * 485
        sheet.paste(im, (x, y + 28))
        draw.text((x, y), f'{idx:02d} / 18', font=font, fill='#171717')
    sheet.save(src / f'contact-sheet-{group+1}.jpg', quality=90)
print('Wrote 3 contact sheets')
