#!/usr/bin/env python3
"""Report common local tools; presence does not prove MCP/auth is configured."""
from __future__ import annotations
import shutil, sys

TOOLS = ['git', 'python', 'python3', 'node', 'npm', 'pnpm', 'docker', 'supabase', 'gh', 'codex']

def main() -> int:
    print(f'Python: {sys.version.split()[0]}')
    for name in TOOLS:
        path = shutil.which(name)
        print(f'{name:12} {path or "NOT FOUND"}')
    print('\nOptional Python package checks:')
    for module in ['pytest', 'playwright', 'ruff']:
        try:
            mod = __import__(module)
            version = getattr(mod, '__version__', 'installed')
            print(f'{module:12} {version}')
        except Exception:
            print(f'{module:12} NOT INSTALLED')
    print('\nThis check does not verify API keys, browser login, MCP server availability, permissions, billing, or remote service health.')
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
