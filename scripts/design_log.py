#!/usr/bin/env python3
"""A shared log of new designs, so each build can see what recent ones looked like.

    design_log.py                                 the last five designs
    design_log.py add "NAME" "LAYOUT" "FONTS"     record your plan before building
    design_log.py change ID "LAYOUT" "FONTS"      you changed the plan
    design_log.py compare ID SCREENSHOT           put your first screen, from a desktop screenshot, beside the last five

Lives in ~/.design-log (set DESIGN_LOG_DIR to move it). Lines are only ever appended, so builds running
side by side can't wipe each other's entries. A later line with the same id updates the earlier one.
"""
import datetime
import json
import os
import secrets
import shutil
import sys
from pathlib import Path

DIR = Path(os.environ.get('DESIGN_LOG_DIR') or Path.home() / '.design-log')
LOG = DIR / 'log.jsonl'
SHOW = 5


def entries():
    merged = {}
    if LOG.exists():
        for line in LOG.read_text(encoding='utf-8').splitlines():
            try:
                row = json.loads(line)
                merged.setdefault(row['id'], {}).update(row)
            except (ValueError, KeyError, TypeError):
                continue
    return list(merged.values())


def write(row):
    DIR.mkdir(parents=True, exist_ok=True)
    with open(LOG, 'a', encoding='utf-8') as log:
        log.write(json.dumps(row, ensure_ascii=False) + '\n')


def show(rows):
    for row in rows:
        print(f"{row.get('date', '')}  {row.get('name', '')}")
        print(f"  layout: {row.get('layout', '')}")
        print(f"  fonts: {row.get('fonts', '')}")
        if row.get('shot'):
            print(f"  screenshot: {DIR / row['shot']}")


def find(entry_id):
    if not any(row['id'] == entry_id for row in entries()):
        sys.exit(f'No design with id {entry_id}.')


def recent():
    rows = entries()[-SHOW:]
    if not rows:
        print('No designs logged yet.')
        return
    show(rows)


def add(name, layout, fonts):
    entry_id = secrets.token_hex(3)
    write(dict(id=entry_id, date=datetime.date.today().isoformat(), name=name, layout=layout, fonts=fonts))
    print(f'Recorded as {entry_id}.')
    others = [row for row in entries() if row['id'] != entry_id][-SHOW:]
    if others:
        print('The other recent designs, including any added while you were planning:\n')
        show(others)
        print(f'\nIf yours matches one of these, rethink the opening and run: design_log.py change {entry_id} "LAYOUT" "FONTS"')


def change(entry_id, layout, fonts):
    find(entry_id)
    write(dict(id=entry_id, layout=layout, fonts=fonts))
    print('Updated.')


def compare(entry_id, screenshot):
    find(entry_id)
    source = Path(screenshot)
    if not source.is_file():
        sys.exit(f'No screenshot at {source}.')
    shots = DIR / 'shots'
    shots.mkdir(parents=True, exist_ok=True)
    others = [row for row in entries() if row['id'] != entry_id and row.get('shot') and (DIR / row['shot']).is_file()]
    others = others[-SHOW:][::-1]
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        saved = shots / f'{entry_id}{source.suffix}'
        shutil.copyfile(source, saved)
        write(dict(id=entry_id, shot=f'shots/{saved.name}'))
        print('Saved.' if others else 'Saved. No earlier screenshots to compare with yet.')
        if others:
            print(f'Open yours ({saved}) and these, side by side in your head:')
            show(others)
        return

    width, gap, head, across = 480, 20, 34, 3
    screen = round(width * 0.625)  # a 1440x900 first screen

    def small(path):
        image = Image.open(path).convert('RGB')
        image = image.resize((width, max(1, round(image.height * width / image.width))))
        return image.crop((0, 0, width, min(image.height, screen)))

    saved = shots / f'{entry_id}.jpg'
    mine = small(source)
    mine.save(saved, quality=85)
    write(dict(id=entry_id, shot=f'shots/{saved.name}'))
    if not others:
        print('Saved. No earlier screenshots to compare with yet.')
        return
    columns = [('YOURS', mine)] + [(row.get('name', ''), Image.open(DIR / row['shot']).convert('RGB')) for row in others]
    rows = (len(columns) + across - 1) // across
    sheet = Image.new('RGB', (gap + min(len(columns), across) * (width + gap), rows * (head + screen) + gap), (128, 128, 128))
    draw = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.load_default(size=18)
    except TypeError:
        font = ImageFont.load_default()
    for i, (label, image) in enumerate(columns):
        x, y = gap + (i % across) * (width + gap), (i // across) * (head + screen)
        draw.text((x, y + 8), label[:40], fill=(255, 255, 255), font=font)
        sheet.paste(image, (x, y + head))
    out = shots / f'sheet-{entry_id}.jpg'
    sheet.save(out, quality=82)
    print(f'Open this image: {out}')
    print('If your first screen looks like one of the others repainted, rework the first screen only, then compare again.')


def main(args):
    if not args:
        recent()
    elif args[0] == 'add' and len(args) == 4:
        add(*args[1:])
    elif args[0] == 'change' and len(args) == 4:
        change(*args[1:])
    elif args[0] == 'compare' and len(args) == 3:
        compare(*args[1:])
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main(sys.argv[1:])
