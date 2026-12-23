#!/usr/bin/env python3
"""Payback-line gate (proposal-generator rule S1, LOCKED 2026-10-29).

A payback claim ("pays for", "pays back", "covers the full", "N times over") may only appear when it is
arithmetic on a placement fee the CLIENT stated on the call. Without a client fee, no payback line at all.

  python3 payback_check.py <proposal.html>                 # no client fee -> ANY payback claim fails
  python3 payback_check.py <proposal.html> --fee 30000     # claims must cite the client's fee ($30k / $30,000)

Exit code 1 on any failure, so build scripts and the pre-ship checklist can't miss it.
Also importable: `find_failures(html, fee=None) -> list[str]`.
"""
import argparse
import re
import sys

VERB = re.compile(r"\bpays? (for|back)|\bcovers? (the|this|it)|times over|\d+(\.\d+)?x over|pays for itself|pays this", re.I)
CONTEXT = re.compile(r"placement|\bfee\b|\bhire\b", re.I)


class _Claim:
    """A sentence is a payback claim when it has a pay/cover verb AND placement/fee context."""
    @staticmethod
    def search(s):
        return VERB.search(s) and CONTEXT.search(s)


CLAIM = _Claim


def _sentences(html):
    text = re.sub(r'data:[a-z/+\-]+;base64,[A-Za-z0-9+/=]+', '', html)
    text = re.sub(r"<style.*?</style>|<script.*?</script>|<!--.*?-->", " ", text, flags=re.S)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"&[a-z#0-9]+;", " ", text)
    text = re.sub(r"\s+", " ", text)
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if CLAIM.search(s)]


def _fee_forms(fee):
    fee = int(fee)
    forms = {f"${fee:,}", f"${fee}"}
    if fee % 1000 == 0:
        forms.add(f"${fee // 1000}k")
    return forms


def find_failures(html, fee=None):
    fails = []
    for s in _sentences(html):
        if fee is None:
            fails.append(f"payback claim but no client-stated fee was given: \"{s}\"")
        elif not any(f.lower() in s.lower() for f in _fee_forms(fee)):
            fails.append(f"payback claim does not use the client's own fee (${int(fee):,}): \"{s}\"")
    return fails


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("html")
    ap.add_argument("--fee", type=float, default=None, help="placement fee the client stated on the call, in dollars")
    a = ap.parse_args()
    fails = find_failures(open(a.html, encoding="utf-8").read(), a.fee)
    if fails:
        print("PAYBACK CHECK FAILED (rule S1):")
        for f in fails:
            print("  -", f)
        sys.exit(1)
    print("payback check: pass")


if __name__ == "__main__":
    main()
