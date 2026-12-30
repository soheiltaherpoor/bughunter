"""Compare ordered synthetic event labels. Positions start at one. The first mismatch locates a symptom, not necessarily its cause."""
import argparse
import json
import math
from pathlib import Path

EXAMPLE = json.loads(r'''{"expected":["created","sent","ack"],"actual":["created","sent","sent","ack"]}''')
EXPECTED = json.loads(r'''{"first_difference":3,"expected":"ack","actual":"sent"}''')


def require(ok):
    if not ok:
        raise ValueError("Invalid or inconsistent input")


def label(value):
    require(type(value) is str and value.strip() and value.isprintable())
    return value


def ids(items):
    require(type(items) is list and all(label(x) for x in items))
    require(len(items) == len(set(items)))
    return items


def number(x):
    require(type(x) in (int, float) and math.isfinite(x) and x >= 0)
    return x


def evaluate(d):
    from itertools import zip_longest
    for key in ("actual","expected"):
        require(type(d[key]) is list and all(label(x) for x in d[key]))
    for n,(a,b) in enumerate(zip_longest(d["expected"],d["actual"]),1):
        if a!=b:
            return {"first_difference":n,"expected":a,"actual":b}
    return {"first_difference":None}


def decode(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs))
    return obj


def invalid(_):
    raise ValueError("Use finite numbers")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path)
    group.add_argument("--example", action="store_true")
    group.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        if args.example:
            output = EXAMPLE
        elif args.self_test:
            require(evaluate(EXAMPLE) == EXPECTED)
            for bad in ({}, None, []):
                try:
                    evaluate(bad)
                except (TypeError, KeyError, ValueError):
                    continue
                raise ValueError("Unexpected acceptance")
            output = {"self_test":"pass"}
        else:
            path = args.input
            require(path.is_file() and not path.is_symlink())
            with path.open("rb") as f:
                raw = f.read(2_000_001)
            require(len(raw) <= 2_000_000)
            data = json.loads(raw.decode("utf-8-sig"), object_pairs_hook=decode, parse_constant=invalid)
            require(type(data) is dict)
            output = evaluate(data)
        print(json.dumps(output, ensure_ascii=False, indent=2, allow_nan=False))
    except (ValueError, KeyError, TypeError, AttributeError, OSError, OverflowError, RecursionError):
        parser.error("Invalid input. Compare your local JSON with --example and check IDs and units.")


if __name__ == "__main__":
    main()
