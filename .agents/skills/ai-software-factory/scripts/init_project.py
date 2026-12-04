#!/usr/bin/env python3
"""Create a non-overwriting AI Software Factory project workspace."""
from __future__ import annotations
import argparse, json, re
from datetime import datetime, timezone
from pathlib import Path

FOLDERS = [
    '00-intake', '01-research', '02-product', '03-architecture', '04-design',
    '05-implementation', '06-quality', '07-release', '08-operations'
]

def slugify(value: str) -> str:
    slug = re.sub(r'[^a-z0-9]+', '-', value.lower()).strip('-')
    if not slug:
        raise ValueError('Project name must contain letters or numbers.')
    return slug[:60]

def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root', required=True, help='New project directory')
    p.add_argument('--name', required=True)
    p.add_argument('--description', default='')
    args = p.parse_args()
    root = Path(args.root).expanduser().resolve()
    if root.exists() and any(root.iterdir()):
        p.error(f'Refusing to overwrite non-empty directory: {root}')
    root.mkdir(parents=True, exist_ok=True)
    for folder in FOLDERS:
        (root / folder).mkdir(parents=True, exist_ok=True)
    now = datetime.now(timezone.utc).isoformat()
    meta = {
        'name': args.name,
        'slug': slugify(args.name),
        'description': args.description,
        'created_at_utc': now,
        'current_stage': 'intake',
        'gate_status': 'NOT_STARTED',
        'deployment_status': 'NOT_DEPLOYED',
        'budget_usd': None,
        'notes': 'Update this state file as the project progresses. Do not store secrets here.'
    }
    (root / 'project-state.json').write_text(json.dumps(meta, indent=2) + '\n', encoding='utf-8')
    (root / 'README.md').write_text(
        f'# {args.name}\n\n{args.description}\n\n'
        'This workspace is managed using the AI Software Factory Codex skills. '
        'See `00-intake/` through `08-operations/` for stage artefacts.\n', encoding='utf-8')
    (root / '00-intake' / 'project-brief.md').write_text(
        f'# Project brief\n- Project: {args.name}\n- Idea: {args.description}\n- Created: {now}\n\n'
        '## Problem hypothesis\n\n## Target user\n\n## Constraints\n\n## Assumptions and open questions\n', encoding='utf-8')
    (root / '08-operations' / 'decision-log.md').write_text('# Decision log\n\n', encoding='utf-8')
    (root / '08-operations' / 'risk-register.md').write_text(
        '# Risk register\n\n| ID | Risk | Likelihood | Impact | Mitigation | Owner | Status |\n|---|---|---|---|---|---|---|\n', encoding='utf-8')
    print(f'Created project workspace: {root}')
    print('No existing non-empty files were overwritten.')
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
