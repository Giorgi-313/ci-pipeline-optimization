from collections import Counter


def summarize(lines):
    counts = Counter()

    for line in lines:
        parts = line.split()

        if not parts:
            continue

        if len(parts) != 3:
            counts["invalid"] += 1
            continue

        status = parts[2]

        if not status.isascii() or not status.isdigit():
            counts["invalid"] += 1
            continue

        if len(status) != 3 or not 100 <= int(status) <= 599:
            counts["invalid"] += 1
            continue

        counts["requests"] += 1
        counts[status[0] + "xx"] += 1

    return dict(counts)