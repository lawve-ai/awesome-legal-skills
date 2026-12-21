#!/usr/bin/env python3
"""breach-sentinel ENISA 2013 severity calculator.

  python3 scripts/enisa.py --dpc 3 --ei 0.75 --confidentiality 0.25 --malicious
          [--integrity 0.25] [--availability 0.5] [--people 250] [--unintelligible] [--json]

SE = DPC x EI + CB  (ENISA, "Recommendations for a methodology of the assessment
of severity of personal data breaches", working document v1.0, December 2013).
  DPC 1, 2, 3 or 4            data processing context
  EI  0.25, 0.5, 0.75 or 1    ease of identification
  CB  = confidentiality + integrity + availability (0, 0.25 or 0.5 each)
        + malicious intent (0 or 0.5)
  Level: SE < 2 low; 2 <= SE < 3 medium; 3 <= SE < 4 high; SE >= 4 very high.
  Flags (do not change the score): more than 100 people; data unintelligible.

This is an aid. ENISA itself says the scores carry no legal consequence
(section 2.2). The program computes; it decides nothing.

Exit codes: 0 = computed; 2 = a value is not on the ENISA scale (message on stderr).
Standard library only; Python 3.9 or later.
"""
import argparse
import json
import sys
from fractions import Fraction

DPC_SCALE = (1, 2, 3, 4)
EI_SCALE = (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1))
CB_STEP = (Fraction(0), Fraction(1, 4), Fraction(1, 2))
MALICIOUS = Fraction(1, 2)
LEVELS = ((Fraction(2), "low"), (Fraction(3), "medium"), (Fraction(4), "high"))
NOTE = ("ENISA 2013 working document: an aid, marked as such. The scores are, in ENISA's own words, "
        "'not meant to bear any significance ... let alone an indication to any legal consequences'. "
        "It decides nothing: the risk under Art. 33(1) and Art. 34(1) is the controller's assessment.")


class ScaleError(Exception):
    pass


def _fraction(text, name, allowed):
    try:
        value = Fraction(str(text))
    except (ValueError, ZeroDivisionError):
        raise ScaleError(f"--{name} '{text}' is not a number.")
    if value not in allowed:
        wanted = ", ".join(_show(a) for a in allowed)
        raise ScaleError(f"--{name} {text} is not on the ENISA scale. Allowed: {wanted}.")
    return value


def _show(value):
    f = float(value)
    return f"{f:g}"


def level_of(se):
    for limit, name in LEVELS:
        if se < limit:
            return name
    return "very_high"


def compute(dpc, ei, confidentiality=0, integrity=0, availability=0, malicious=False,
            people=None, unintelligible=False):
    """Scores are given as numbers or text; returns a dict. Raises ScaleError."""
    dpc_f = _fraction(dpc, "dpc", [Fraction(x) for x in DPC_SCALE])
    ei_f = _fraction(ei, "ei", EI_SCALE)
    conf = _fraction(confidentiality, "confidentiality", CB_STEP)
    integ = _fraction(integrity, "integrity", CB_STEP)
    avail = _fraction(availability, "availability", CB_STEP)
    mal = MALICIOUS if malicious else Fraction(0)
    cb = conf + integ + avail + mal
    se = dpc_f * ei_f + cb
    return {
        "dpc": int(dpc_f), "ei": float(ei_f), "cb": float(cb), "se": float(se),
        "level": level_of(se),
        "arithmetic": (f"SE = DPC x EI + CB = {_show(dpc_f)} x {_show(ei_f)} + {_show(cb)} "
                       f"= {_show(dpc_f * ei_f)} + {_show(cb)} = {_show(se)}"),
        "cb_parts": {"confidentiality": float(conf), "integrity": float(integ),
                     "availability": float(avail), "malicious_intent": float(mal)},
        "flags": {"over_100_people": bool(people is not None and people > 100),
                  "data_unintelligible": bool(unintelligible)},
        "note": NOTE,
    }


def render(r):
    parts = r["cb_parts"]
    lines = [
        r["arithmetic"],
        f"CB = confidentiality {_show(parts['confidentiality'])} + integrity {_show(parts['integrity'])} "
        f"+ availability {_show(parts['availability'])} + malicious intent {_show(parts['malicious_intent'])}",
        f"Level: {r['level']}   (SE below 2 low; 2 to below 3 medium; 3 to below 4 high; 4 or more very high)",
        "Flags: over 100 people: " + ("yes" if r["flags"]["over_100_people"] else "no")
        + "; data unintelligible: " + ("yes" if r["flags"]["data_unintelligible"] else "no"),
        NOTE,
        f"For the head: enisa: {{dpc: {r['dpc']}, ei: {_show(r['ei'])}, cb: {_show(r['cb'])}, "
        f"se: {_show(r['se'])}, level: {r['level']}}}",
    ]
    return "\n".join(lines)


def main(argv=None):
    p = argparse.ArgumentParser(
        prog="enisa.py",
        description="ENISA 2013 severity: SE = DPC x EI + CB. An aid; it decides nothing.",
        epilog="Exit codes: 0 computed; 2 a value is not on the ENISA scale (message on stderr).")
    p.add_argument("--dpc", required=True, help="data processing context: 1, 2, 3 or 4")
    p.add_argument("--ei", required=True, help="ease of identification: 0.25, 0.5, 0.75 or 1")
    p.add_argument("--confidentiality", default="0", help="loss of confidentiality: 0, 0.25 or 0.5")
    p.add_argument("--integrity", default="0", help="loss of integrity: 0, 0.25 or 0.5")
    p.add_argument("--availability", default="0", help="loss of availability: 0, 0.25 or 0.5")
    p.add_argument("--malicious", action="store_true", help="malicious intent (adds 0.5)")
    p.add_argument("--people", type=int, metavar="N", help="number of people affected (flag above 100)")
    p.add_argument("--unintelligible", action="store_true",
                   help="data unintelligible, e.g. strong encryption without key compromise (flag)")
    p.add_argument("--json", action="store_true", help="print the result as JSON")
    args = p.parse_args(argv)
    if args.people is not None and args.people < 1:
        print("enisa.py: --people must be a whole number from 1 (the number of people affected).",
              file=sys.stderr)
        return 2
    try:
        result = compute(args.dpc, args.ei, args.confidentiality, args.integrity, args.availability,
                         args.malicious, args.people, args.unintelligible)
    except ScaleError as exc:
        print(f"enisa.py: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, ensure_ascii=False) if args.json else render(result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
