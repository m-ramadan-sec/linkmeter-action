"""Gate exported throughput evidence without uploading or opening the tested links."""
import json
import math


def evaluate(raw, threshold):
    rows = json.loads(raw)
    if not isinstance(rows, list) or not 1 <= len(rows) <= 1000 or not 0 <= threshold <= 1e9:
        raise ValueError
    successful = []
    for index, row in enumerate(rows, 1):
        if not isinstance(row, dict):
            raise ValueError
        rate, position = row.get("mbps"), row.get("ordinal")
        if (type(position) is not int or not 1 <= position <= 1000000
                or type(rate) not in (int, float) or not math.isfinite(rate)
                or not 0 <= rate <= 1e9):
            raise ValueError
        if row.get("problem") is not None:
            if not isinstance(row["problem"], str) or not row["problem"] or rate != 0:
                raise ValueError
            continue
        if not rate:
            raise ValueError
        successful.append((rate, position, index))
    successful.sort(key=lambda x: (-x[0], x[1], x[2]))
    rate, position, _ = successful[0] if successful else (0, 0, 0)
    summary = ["### LinkMeter · Download comparison",
               f"{len(successful)} of {len(rows)} measurements succeeded. Minimum {threshold:g} Mbps.",
               "", "| Input | Mbps |", "|---:|---:|"]
    for value, ordinal, _ in successful[:10]:
        summary.append(f"| {ordinal} | {value:.3f} |")
    output = {"winner": position, "mbps": rate, "successful": len(successful),
              "failed": len(rows) - len(successful)}
    return output, summary, bool(successful) and rate >= threshold
