"""Single source for the community access bullets in EVERY agreement type.

Pilot and retainer clients get the standard community service, the same list a
community-bundle buyer gets (Reyhan, 2026-10-31). The list lives once, in
community_agreement_defaults.json -> membership_items. Pilot generators import
it from here; they never hand-type their own copy.

Why: the pilot clause was hand-typed from an old reference note and drifted to
"Weekly live Q&A calls with Reyhan Khan" after the community moved to two calls
(Wednesday + Friday). Sean McDermott's agreement went out of date that way.
preship_check.py G-COMM-2 now fails any agreement missing the two-call line or
the discount line.
"""
import json
import os

_HERE = os.path.dirname(os.path.abspath(__file__))


def community_items():
    with open(os.path.join(_HERE, "community_agreement_defaults.json")) as f:
        return list(json.load(f)["membership_items"])
