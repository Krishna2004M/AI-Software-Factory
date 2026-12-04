#!/usr/bin/env python3
"""Append provider-reported token usage and calculate approximate cost."""
from __future__ import annotations
import argparse, json
from datetime import datetime, timezone
from pathlib import Path


def load_records(path: Path):
    if not path.exists():
        return []
    records = []
    with path.open(encoding='utf-8') as f:
        for lineno, line in enumerate(f, 1):
            if not line.strip():
                continue
            try:
                rec = json.loads(line)
                for key in ('input_tokens', 'output_tokens', 'input_usd_per_million', 'output_usd_per_million'):
                    if key not in rec:
                        raise ValueError(f'missing {key}')
                records.append(rec)
            except Exception as exc:
                raise ValueError(f'Invalid JSONL at line {lineno}: {exc}') from exc
    return records


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest='command', required=True)
    log = sub.add_parser('log', help='Append one API usage record')
    log.add_argument('--file', required=True)
    log.add_argument('--provider', required=True)
    log.add_argument('--model', required=True)
    log.add_argument('--task', required=True)
    log.add_argument('--input-tokens', type=int, required=True)
    log.add_argument('--output-tokens', type=int, required=True)
    log.add_argument('--input-usd-per-million', type=float, required=True)
    log.add_argument('--output-usd-per-million', type=float, required=True)
    log.add_argument('--cached-input-tokens', type=int, default=0)
    log.add_argument('--cached-input-usd-per-million', type=float, default=None, help='Optional provider cached-input rate; if omitted, cached tokens are priced at the normal input rate')
    report = sub.add_parser('report', help='Summarise usage and estimated costs')
    report.add_argument('--file', required=True)
    report.add_argument('--inr-per-usd', type=float, default=None)
    args = p.parse_args()
    path = Path(args.file).expanduser().resolve()
    if args.command == 'log':
        vals = [args.input_tokens, args.output_tokens, args.cached_input_tokens]
        if any(v < 0 for v in vals) or args.cached_input_tokens > args.input_tokens:
            p.error('Token counts must be non-negative; cached input cannot exceed input tokens.')
        if args.input_usd_per_million < 0 or args.output_usd_per_million < 0:
            p.error('Unit prices must be non-negative.')
        if args.cached_input_usd_per_million is not None and args.cached_input_usd_per_million < 0:
            p.error('Cached input unit price must be non-negative.')
        rec = {
            'timestamp_utc': datetime.now(timezone.utc).isoformat(),
            'provider': args.provider, 'model': args.model, 'task': args.task,
            'input_tokens': args.input_tokens, 'output_tokens': args.output_tokens,
            'cached_input_tokens': args.cached_input_tokens,
            'input_usd_per_million': args.input_usd_per_million,
            'output_usd_per_million': args.output_usd_per_million,
            'cached_input_usd_per_million': args.cached_input_usd_per_million,
            'price_basis': 'user-supplied/provider-published; verify current pricing'
        }
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open('a', encoding='utf-8') as f:
            f.write(json.dumps(rec, ensure_ascii=False) + '\n')
        print(f'Appended usage record to {path}')
        return 0
    records = load_records(path)
    total_in = sum(r['input_tokens'] for r in records)
    total_out = sum(r['output_tokens'] for r in records)
    total_cached = sum(r.get('cached_input_tokens', 0) for r in records)
    usd = 0.0
    for r in records:
        cached = min(r.get('cached_input_tokens', 0), r['input_tokens'])
        cached_rate = r.get('cached_input_usd_per_million')
        if cached_rate is None:
            cached_rate = r['input_usd_per_million']
        uncached = r['input_tokens'] - cached
        usd += (uncached * r['input_usd_per_million'] + cached * cached_rate + r['output_tokens'] * r['output_usd_per_million']) / 1_000_000
    print(f'Records: {len(records)}')
    print(f'Input tokens: {total_in:,} (cached input noted: {total_cached:,})')
    print(f'Output tokens: {total_out:,}')
    print(f'Estimated USD: ${usd:.6f}')
    if args.inr_per_usd is not None:
        print(f'Estimated INR at {args.inr_per_usd:g} INR/USD: ₹{usd * args.inr_per_usd:,.2f}')
    print('Note: rates are per-record values supplied when logging; verify provider billing, discounts, taxes, and cached-token pricing. If no cached-input rate was supplied, cached tokens were priced at the normal input rate.')
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
