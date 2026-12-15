"""Generate a deterministic month of synthetic calls and summarize outcomes."""
from collections import defaultdict, deque
from random import Random


def generate(count=30000):
    rng = Random(42)
    for _ in range(count):
        yield (rng.randrange(30 * 1440), rng.randrange(2000),
               rng.choice(('in', 'out')), rng.random() < 0.8)


def summary(events, window=30):
    """Match one successful outgoing call to the oldest eligible missed call."""
    pending = defaultdict(deque)
    inbound = missed = reached = 0
    for minute, caller, direction, answered in sorted(events, key=lambda row: row[0]):
        if direction == 'in':
            inbound += 1
            if not answered:
                missed += 1
                pending[caller].append(minute)
        elif direction == 'out' and answered:
            queue = pending[caller]
            while queue and minute - queue[0] > window:
                queue.popleft()
            if queue:
                queue.popleft()
                reached += 1
    return dict(inbound=inbound, missed=missed, reached=reached,
                miss_rate=round(100 * missed / inbound, 2) if inbound else None)


if __name__ == '__main__':
    import json
    print(json.dumps(summary(generate()), indent=2))
