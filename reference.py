"""Search the bundled offline reference. All output is JSON."""

import argparse
import json
import unicodedata
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "reference"


def records():
    for part in sorted(SOURCE.glob("*.jsonl")):
        with part.open(encoding="utf-8") as stream:
            for line in stream:
                yield from json.loads(line)["entries"]


def find(query):
    """Use exact identifiers first, then match all terms by substring."""
    query = query.strip()
    if not query:
        raise ValueError("Supply a search term")
    if query.upper().startswith("U+"):
        query = chr(int(query.partition("+")[2], 16))
    if len(query) == 1 or len(unicodedata.normalize("NFC", query)) == 1:
        decomposed = unicodedata.normalize("NFD", query)
        yield from (r for r in records() if r["nfd"] == decomposed)
        return
    terms = query.casefold().split()
    for row in records():
        fields = [str(v).casefold() for v in row.values()]
        if all(any(term in field for field in fields) for term in terms):
            yield row


def related(query):
    """Find probes containing this code point after the first NFD position."""
    if query.upper().startswith("U+"):
        code = int(query.partition("+")[2], 16)
    elif len(query) == 1:
        code = ord(query)
    else:
        raise ValueError("Expected one character or a U+ code point")
    with (SOURCE.parent / "marks.jsonl").open(encoding="utf-8") as stream:
        for line in stream:
            row = json.loads(line)
            if row["code"] == code:
                ids = set(row["members"])
                yield from (r for r in records() if r["character"] in ids)
                return


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "query", nargs="+", help="code point, character or Unicode name"
    )
    parser.add_argument(
        "--limit", type=int, default=10, help="Maximum results (default 10)"
    )
    parser.add_argument(
        "--mark",
        action="store_true",
        help="Find probes containing this code point after the first NFD position",
    )
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("Expected a positive limit")
    try:
        lookup = related if args.mark else find
        result = list(lookup(" ".join(args.query)))
    except ValueError as error:
        parser.error(str(error))
    print(
        json.dumps(
            {"total": len(result), "results": result[: args.limit]},
            ensure_ascii=False,
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
