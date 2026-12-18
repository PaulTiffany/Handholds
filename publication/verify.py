"""Read-only verification of the publication kit. Optional masters stay local."""
from pathlib import Path
from urllib.parse import unquote
from collections import Counter
from itertools import pairwise
import csv
import hashlib
import json
import re
import struct
import subprocess

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / 'delivery'
R = ROOT / 'record'
MASTER = '2fde603789317e313717fef2e5e274972c29b0a8a51bfb74b99d0c40ebe997ba'


def read(p):
    return p.read_text(encoding='utf-8-sig')


def seconds(time):
    total = 0
    for field in time.split(':'):
        total = total * 60 + int(field)
    return total


def check_delivery():
    # The original checksum list predates the poster and YouTube sheet.
    sums = dict(reversed(line.split('  ', 1))
                for line in read(D / 'SHA256SUMS.txt').splitlines())
    assert len(sums) == 6 and sums['The Handholds.mp4'] == MASTER
    for name, sha in sums.items():
        path = D / name
        if name in {'The Handholds.wav', 'The Handholds.mp4'} and not path.exists():
            print('Local master absent in this checkout:', name)
            continue
        with path.open('rb') as f:
            assert hashlib.file_digest(f, 'sha256').hexdigest() == sha, name
    chapters = json.loads(read(R / 'chapters.json'))
    assert len(chapters) == 13
    video = D / 'The Handholds.mp4'
    if video.exists():
        probe = subprocess.check_output(['ffprobe', '-v', 'error', '-show_chapters',
                                         '-of', 'json', str(video)])
        assert chapters == json.loads(probe)['chapters']
        print('Accepted MP4 hash and chapter times verified.')
    words = list(csv.DictReader(read(D / 'Word timings.csv').splitlines()))
    assert Counter(row['source'][0] for row in words) == {'C': 31, 'N': 798}
    assert read(D / 'English captions.srt').count(' --> ') == 132
    for name, count in [('audio', 10), ('picture', 57)]:
        rows = list(csv.DictReader(read(R / (name + '.csv')).splitlines()))
        assert len(rows) == count and all(re.fullmatch('[a-f0-9]{64}', r['sha256']) for r in rows)
    assert len(json.loads(read(R / 'shots.json'))) == 59
    return chapters


def check_poster():
    png = (D / 'thumbnail.png').read_bytes()
    jpg = (D / 'thumbnail.jpg').read_bytes()
    assert png.startswith(b'\x89PNG\r\n\x1a\n') and jpg.startswith(b'\xff\xd8')
    assert jpg.endswith(b'\xff\xd9') and png.endswith(b'IEND\xaeB\x60\x82')
    assert struct.unpack('>HH', jpg[jpg.index(b'\xff\xc0')+5:][:4]) == (720, 1280)
    assert struct.unpack('>II', png[16:24]) == (1280, 720)
    assert max(len(png), len(jpg)) < 2_000_000
    print('1280 x 720, PNG and JPEG bytes:', len(png), len(jpg))


def check_docs(chapters):
    home = read(ROOT / 'README.md')
    history = read(ROOT / 'PROVENANCE.md')
    sheet = read(D / 'YOUTUBE.md')
    for doc in [ROOT / 'README.md', ROOT / 'PROVENANCE.md', *D.glob('*.md')]:
        content = read(doc)
        links = re.findall(r'\]\(([^)]+)\)', content)
        links += re.findall(r'^\[film\]: (\S+)', content, re.M)
        for url in links:
            if url.startswith('https://'):
                continue
            target, _, anchor = url.partition('#')
            path = (doc.parent / unquote(target)).resolve() if target else doc
            assert path.is_relative_to(ROOT) and path.exists(), (doc, url)
            if anchor:
                assert (f'id="{anchor}"' in read(path) or
                        f'## {anchor}' in read(path).lower().splitlines()), (doc, url)
    title, description, tags = re.findall(r'```text\n(.*?)\n```', sheet, re.S)
    assert len(title) <= 100 and len(description) <= 5000
    assert len(tags) + 2 * sum(' ' in t.strip() for t in tags.split(',')) <= 500
    times = [seconds(t) for t in re.findall(r'^(\d\d:\d\d) ', description, re.M)]
    assert times == [round(float(chapters[i]['start_time'])) for i in (0,2,3,4,5,6,7,8,10,11)]
    assert min(b-a for a,b in pairwise(times + [float(chapters[-1]['end_time'])])) >= 10
    cards = [s.strip('|').strip().split(' | ') for s in sheet.splitlines()
             if re.match(r'^\| \d\d:\d\d ', s)]
    ids = ['n2HJy1-dEHA', 'kQBwtgkHnC4', 'IIjwI9CX4Vs', 'vpu4tmhyj04']
    assert [seconds(c[0]) for c in cards] == [29, 59, 124, 270]
    for (when, link, message, teaser), vid in zip(cards, ids, strict=True):
        url = re.search(r'\((https://[^)]+)\)', link)[1]
        assert vid in url and url in description and url in home
        assert 1 <= len(message) <= 30 and 1 <= len(teaser) <= 30
        print(when, vid, 'message / teaser lengths', len(message), len(teaser))
    external = re.findall(r'\[(7:\d\d:\d\d)\]\(https://www.youtube.com/watch\?v=kQBwtgkHnC4&t=(\d+)s\)', history)
    assert len(external) == 5 and all(seconds(t) == int(n) for t,n in external)
    for link in ['https://github.com/BGI-Foundry/Omega/tree/main',
                 'https://github.com/trueagi-io/FabricPC',
                 'https://www.youtube.com/watch?v=kQBwtgkHnC4&t=27542s']:
        assert all(link in doc for doc in (home, history, description)), link
    print('Chapters:', len(times), 'lengths of title, description and tags:',
          len(title), len(description), len(tags))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    check_docs(check_delivery())
    check_poster()
    print('Publication checks passed.')
