#!/usr/bin/env python3
"""Read real accessibility bounds; tap only visible controls, no game injection."""
import argparse
import re
import subprocess
import time
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from PIL import Image

APP = 'com.arenaforgepro.game.v310test'
SIZE = (740, 360)


def button(xml, label, minimum=(24, 24)):
    matches = []
    for node in ET.fromstring(xml).iter('node'):
        a = node.attrib
        if (a.get('package') != APP or a.get('class') != 'android.widget.Button'
                or a.get('enabled') != 'true' or a.get('clickable') != 'true'
                or not label(a.get('text', ''))):
            continue
        m = re.fullmatch(r'\[(\d+),(\d+)\]\[(\d+),(\d+)\]', a.get('bounds', ''))
        if not m:
            continue
        l, t, r, b = map(int, m.groups())
        if 0 <= l < r <= SIZE[0] and 0 <= t < b <= SIZE[1] and r-l >= minimum[0] and b-t >= minimum[1]:
            matches.append(((l+r)//2, (t+b)//2))
    return matches[0] if len(matches) == 1 else None


def adb(*args):
    return subprocess.check_output(['adb', *args], timeout=35)


def capture(out, name):
    # A dump may report a null root during cold boot and still exit zero.
    # Remove the prior dump so no stale accessibility result can be accepted.
    adb('shell', 'rm', '-f', '/sdcard/v310-guest.xml')
    adb('shell', 'uiautomator', 'dump', '/sdcard/v310-guest.xml')
    xml = adb('shell', 'cat', '/sdcard/v310-guest.xml')
    ET.fromstring(xml)
    (out / (name + '.xml')).write_bytes(xml)
    file = out / (name + '.png')
    file.write_bytes(adb('exec-out', 'screencap', '-p'))
    with Image.open(file) as im:
        if im.format != 'PNG' or im.size != SIZE:
            raise ValueError(f'{name}: unexpected screen {im.size}')
        counts = Counter(im.convert('RGB').getdata())
    visible = len(counts) >= 8 and max(counts.values()) < .995 * SIZE[0]*SIZE[1]
    print(name, 'colors=', len(counts), 'nonblank=', visible, flush=True)
    return xml, visible


def wait_button(out, name, label, seconds, require_guest_gone=False):
    deadline = time.monotonic() + seconds
    last_error = None
    while time.monotonic() < deadline:
        try:
            xml, visible = capture(out, name)
        except (subprocess.CalledProcessError, subprocess.TimeoutExpired, ET.ParseError) as exc:
            # Retry observation only; never replay a tap or bypass game startup.
            last_error = str(exc)
            print(name, 'transient accessibility capture:', last_error, flush=True)
            time.sleep(1)
            continue
        if require_guest_gone and button(xml, lambda s: s.startswith('Misafir olarak oyna')):
            time.sleep(1)
            continue
        p = button(xml, label)
        if visible and p:
            return p
        time.sleep(1)
    raise RuntimeError(f'{name}: no unique visible actionable button before deadline; last capture error={last_error}')


def main():
    p = argparse.ArgumentParser()
    p.add_argument('apk', type=Path)
    p.add_argument('out', type=Path)
    a = p.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    try:
        adb('install', str(a.apk))
        adb('shell', 'wm', 'density', '160')
        adb('shell', 'wm', 'size', '360x740')
        adb('shell', 'svc', 'wifi', 'disable')
        adb('shell', 'svc', 'data', 'disable')
        adb('logcat', '-c')
        adb('shell', 'am', 'start', '-W', '-n', APP+'/com.arenaforgepro.game.GameActivity')
        guest = wait_button(a.out, 'guest-before', lambda s: s.startswith('Misafir olarak oyna'), 100)
        adb('shell', 'input', 'tap', *map(str, guest))
        arena = wait_button(a.out, 'guest-after', lambda s: s == 'ARENA', 60, True)
        adb('shell', 'input', 'tap', *map(str, arena))
        # Record actual Arena panel. Do not bypass tutorial, queue or deck.
        wait_button(a.out, 'arena-panel', lambda s: s.strip() == 'SAVAŞ', 60, True)
        print('GUEST_AND_ARENA_PANEL_GATE_PASS', flush=True)
    finally:
        try:
            (a.out/'runtime.txt').write_bytes(adb('logcat', '-d', '-s', 'AndroidRuntime:F'))
            (a.out/'webview.txt').write_bytes(adb('shell', 'dumpsys', 'webviewupdate'))
            (a.out/'last.png').write_bytes(adb('exec-out', 'screencap', '-p'))
        except Exception as exc:
            print('Evidence capture failed:', exc, flush=True)


if __name__ == '__main__':
    main()
