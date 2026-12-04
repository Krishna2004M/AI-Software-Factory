#!/usr/bin/env python3
"""Check presence of phase deliverables; this is not a quality certification."""
from __future__ import annotations
import argparse
from pathlib import Path

REQUIRED = {
    'intake': ['00-intake/project-brief.md'],
    'research': ['00-intake/project-brief.md', '01-research/market-research.md'],
    'prd': ['01-research/market-research.md', '02-product/PRD.md', '02-product/requirements-traceability.csv'],
    'architecture': ['02-product/PRD.md', '03-architecture/architecture.md', '03-architecture/data-model.md', '03-architecture/security-architecture.md'],
    'design': ['02-product/PRD.md', '04-design/design-spec.md', '04-design/design-review.md'],
    'implementation': ['03-architecture/architecture.md', '04-design/design-spec.md', '05-implementation/frontend-report.md', '05-implementation/backend-report.md'],
    'qa': ['02-product/PRD.md', '05-implementation/frontend-report.md', '05-implementation/backend-report.md', '06-quality/test-plan.md', '06-quality/test-results.md', '06-quality/security-review.md'],
    'release': ['06-quality/test-results.md', '06-quality/security-review.md', '07-release/release-readiness.md'],
}

def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root', required=True, help='Project workspace path')
    p.add_argument('--phase', choices=list(REQUIRED) + ['all'], default='all')
    args = p.parse_args()
    root = Path(args.root).expanduser().resolve()
    if not root.is_dir():
        p.error(f'Project directory not found: {root}')
    phases = list(REQUIRED) if args.phase == 'all' else [args.phase]
    failures = 0
    for phase in phases:
        missing = []
        for rel in REQUIRED[phase]:
            path = root / rel
            if not path.is_file() or path.stat().st_size == 0:
                missing.append(rel)
        print(f'[{"PASS" if not missing else "MISSING"}] {phase}')
        for item in missing:
            print(f'  - {item}')
        failures += len(missing)
    print('\nPresence check only: this script does not assess content quality, correctness, security, design quality, or test validity.')
    return 1 if failures else 0

if __name__ == '__main__':
    raise SystemExit(main())
