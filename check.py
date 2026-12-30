#!/usr/bin/env python3
"""推送前跑，CI 跑的也是它：简报脚本的测试、版本号和变更记录对得上、文档里的相对链接都在。"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SKILL = ROOT / 'foreman-orca'
bad = []

if subprocess.run([sys.executable, str(SKILL / 'scripts' / 'test_brief.py')]).returncode:
    bad.append('test_brief.py 没过')

version = re.search(r'^\s*version:\s*"([^"]+)"', (SKILL / 'SKILL.md').read_text(encoding='utf-8'), re.M)
latest = re.search(r'^## (\S+)', (SKILL / 'CHANGELOG.md').read_text(encoding='utf-8'), re.M)
if not version or not latest or version.group(1) != latest.group(1):
    bad.append('SKILL.md 的版本号和 CHANGELOG.md 最上面一条对不上')

files = subprocess.run(['git', '-C', str(ROOT), 'ls-files', '-z', '*.md'], stdout=subprocess.PIPE, check=True)
for name in filter(None, files.stdout.decode('utf-8').split('\0')):
    path = ROOT / name
    if not path.exists():
        continue
    for link in re.findall(r'\]\(([^)\s]+)\)', path.read_text(encoding='utf-8')):
        target = link.split('#')[0]
        if target and not re.match(r'[a-z]+:', target) and not (path.parent / target).exists():
            bad.append('%s 里的链接打不开：%s' % (name, link))

for x in bad:
    print('不通过：' + x, file=sys.stderr)
if not bad:
    print('检查通过')
sys.exit(1 if bad else 0)
