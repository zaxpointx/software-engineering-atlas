#!/usr/bin/env python3
"""Structure checks for this atlas. No network access.

Fails when the index is malformed or out of date, an entry is missing from its page or lacks its standard
fields, a study card lacks a pinned commit, or a relative link points at nothing.
"""
import csv
import re
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_index  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
COLUMNS = ['id', 'type', 'title', 'topic', 'level', 'cost', 'license', 'platform_fit', 'url', 'path', 'tag', 'date_checked', 'summary']
LEADS = ['id', 'name', 'kind', 'maker', 'url', 'found_in', 'note']
FIELDS = ['**What it is:**', '**What you learn:**', '**Start here:**', '**Sources']
VALUES = {'type': {'project', 'guide', 'source', 'research', 'study'}, 'level': {'beginner', 'intermediate', 'advanced'},
          'platform_fit': {'arm-ok', 'arm-partial', 'x86-only', 'web', 'n/a', 'unknown'},
          'tag': {'KNOWN', 'CORROBORATED', 'INFERRED', 'UNKNOWN'}, 'cost': {'free', 'freemium', 'paid'}}


def table(name):
    with (ROOT / 'index' / name).open(newline='', encoding='utf-8') as handle:
        reader = csv.DictReader(handle)
        return reader.fieldnames, list(reader)


def check_index():
    columns, rows = table('entries.csv')
    lead_columns, leads = table('leads.csv')
    if columns != COLUMNS or lead_columns != LEADS:
        yield 'index columns are wrong'
        return
    seen = set()
    for row in rows + leads:
        if row['id'] in seen:
            yield f'{row["id"]}: listed twice'
        seen.add(row['id'])
    for row in rows:
        for column in COLUMNS:
            if not (row[column] or '').strip():
                yield f'{row["id"]}: empty {column}'
        for column, allowed in VALUES.items():
            if row[column] not in allowed:
                yield f'{row["id"]}: bad {column} {row[column]!r}'
        if not row['url'].startswith('https://'):
            yield f'{row["id"]}: url must be https'
        try:
            if date.fromisoformat(row['date_checked']) > date.today():
                yield f'{row["id"]}: date_checked is in the future'
        except ValueError:
            yield f'{row["id"]}: date_checked is not YYYY-MM-DD'
        page = ROOT / row['path']
        if not page.is_file():
            yield f'{row["id"]}: no page {row["path"]}'
        elif row['path'].startswith('projects/'):
            text = page.read_text(encoding='utf-8')
            at = text.find(f'`{row["id"]}`')
            end = text.find('\n### ', at)
            block = text[at:end if end > 0 else None] if at >= 0 else ''
            for field in FIELDS:
                if field not in block:
                    yield f'{row["path"]}: {row["id"]} has no {field}'
            if '<https://' not in block:
                yield f'{row["path"]}: {row["id"]} has no source link'
    if (ROOT / 'index/entries.json').read_text(encoding='utf-8') != build_index.build():
        yield 'index/entries.json is out of date: run python3 scripts/build_index.py'


def check_pages():
    for page in ROOT.rglob('*.md'):
        if any(part.startswith('.') for part in page.relative_to(ROOT).parts):
            continue
        text, name = page.read_text(encoding='utf-8'), page.relative_to(ROOT)
        for target in re.findall(r'\[[^\]]*\]\(([^)\s]+)\)', text):
            path = target.split('#', 1)[0]
            if path and not re.match(r'[a-z]+:', target) and not (page.parent / path).resolve().exists():
                yield f'{name}: broken link {target}'
        if name.parts[0] == 'cards' and name.name != 'README.md':
            if not re.search(r'pinned at `[0-9a-f]{40}`', text):
                yield f'{name}: needs a pinned commit'
            for part in ('**What it is:**', '## How it works', '## Try it', '## Sources'):
                if part not in text:
                    yield f'{name}: missing {part}'


if __name__ == '__main__':
    problems = [*check_index(), *check_pages()]
    print('\n'.join(problems) or 'atlas structure OK')
    sys.exit(bool(problems))
