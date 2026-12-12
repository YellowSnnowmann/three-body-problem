"""Ask `any_start.chem.py` again about starts that are still open, with long runs.

It calls `what_happens_to(rows, "1/1000")` with no time, as `any_start_map.py` does, and changes
nothing in the programs. So an answer that is final (`leaves`, `hit`, `stay`, `part`) is as good as
any other of `any_start`. A run that is stopped proves nothing.

The starts are read from a queue file, one number to a line. It is read again each time a run ends,
so it can be edited while the script runs. Each run is a process of its own, with a limit on the
clock. A row is added to the table as each run ends. Every minute a run writes the steps it has
taken, the time it has reached, and its bits to `<logs>/<number>.log`.

The programs have no dependencies, so PyPy can run them, about 1.5 times as fast as CPython:

    PYTHONPATH=../chemlean/src PYTHONDONTWRITEBYTECODE=1 nice pypy3.11 \
        three_bodies/settle_starts_run.py --queue queue.txt --workers 32 --seconds 10800 \
        --out three_bodies/data/settle_starts.csv --logs logs

`--one N` follows one start and prints its row. It runs as well with `uv run python`, which is how
the answers were checked a second time.
"""

import argparse
import csv
import json
import os
import platform
import signal
import subprocess
import sys
import time
from pathlib import Path

import any_start_map

SIZE = "1/1000"
COLUMNS = (
    "number",
    "answer",
    "final",
    "who",
    "sure at (s)",
    "sure at, exact (s)",
    "steps",
    "bits",
    "seconds",
    "reached (s)",
    "python",
)


class Late(BaseException):
    """A start took longer than allowed. Not an `Exception`, so no program catches it."""


def _alarm(signum, frame):
    raise Late


def one(number, seconds, logs, bits=None):
    """Follow one start, and give its row. `bits` is what the first try starts with."""
    any_start_map.load()
    loaded = any_start_map.LOADED["any"]
    if bits is not None:  # A choice of cost alone: any number of bits holds the true motion.
        loaded._settled._FIRST_BITS = bits
    watched = loaded._settled._Watched
    plain = watched.step
    began = time.time()
    seen = {"said": began, "steps": 0, "reached": 0.0, "bits": 0}
    log = None if logs is None else (Path(logs) / f"{number}.log").open("a")

    def step(run, h=None):
        plain(run, h)
        seen.update(steps=run.steps, bits=run.bits, reached=float(run.passed * run.time.value))
        if log is not None and time.time() - seen["said"] > 60:
            seen["said"] = time.time()
            log.write(
                f"{seen['said'] - began:.0f} s on the clock, {run.steps} steps, "
                f"t = {seen['reached']:.6g}, {run.bits} bits\n"
            )
            log.flush()

    watched.step = step
    row = dict.fromkeys(COLUMNS, "")
    row |= {"number": number, "python": platform.python_implementation()}
    signal.signal(signal.SIGALRM, _alarm)
    signal.alarm(seconds)
    try:
        got = loaded.what_happens_to(any_start_map.draw("litmas", number), SIZE)
        signal.alarm(0)
        who = got.leaver if got.kind == "leaves" else None
        if got.kind == "hit":
            who = f"{got.pair[0]} {got.pair[1]}"
        row.update(answer=got.kind, final=got.final, steps=got.steps, bits=got.bits)
        row["who"] = "" if who is None else who
        if got.time is not None:
            row["sure at (s)"] = f"{float(got.time.value):.10g}"
            row["sure at, exact (s)"] = str(got.time.value)
    except Late:
        row.update(answer="late", steps=seen["steps"], bits=seen["bits"])
    except Exception as problem:  # A run without an answer is written down, not dropped.
        row["answer"] = f"error: {type(problem).__name__}: {problem}"[:200]
    finally:
        signal.alarm(0)
    row["seconds"] = round(time.time() - began)
    row["reached (s)"] = f"{seen['reached']:.6g}"
    return row


def _next(queue, taken):
    """The first number of the queue file that has not been taken, or `None`."""
    for line in queue.read_text().split():
        if int(line) not in taken:
            return int(line)
    return None


def _alive(logs):
    """How many runs that log to this folder are still going, of this script or of another copy."""
    count = 0
    for file in logs.glob("*.pid"):
        try:
            os.kill(int(file.read_text()), 0)
        except (OSError, ValueError):
            continue
        count += 1
    return count


def many(queue, workers, seconds, out, logs, cap=None):
    """Run the queue on `workers` processes, and add a row to `out` as each run ends.

    With `cap`, a run is started only while fewer than `cap` runs log to `logs`. So a second copy
    with another limit on the clock can take the places of the first as they come free.
    """
    logs.mkdir(parents=True, exist_ok=True)
    taken, running = set(), {}
    if not out.exists():
        with out.open("w", newline="") as file:
            csv.DictWriter(file, COLUMNS, lineterminator="\n").writeheader()
    while True:
        while len(running) < workers and (cap is None or _alive(logs) < cap):
            if (number := _next(queue, taken)) is None:
                break
            taken.add(number)
            command = [sys.executable, __file__, "--one", str(number)]
            command += ["--seconds", str(seconds), "--logs", str(logs)]
            running[number] = (
                subprocess.Popen(command, stdout=subprocess.PIPE, text=True),
                time.time(),
            )
            (logs / f"{number}.pid").write_text(str(running[number][0].pid))
        if not running and _next(queue, taken) is None:
            return
        time.sleep(5)
        for number, (process, began) in list(running.items()):
            if process.poll() is None:
                continue
            said = process.stdout.read().strip().splitlines()
            if said:
                row = json.loads(said[-1])
            else:  # Stopped by hand, or died. It proves nothing either way.
                row = dict.fromkeys(COLUMNS, "")
                row |= {"number": number, "answer": "stopped"}
                row["seconds"] = round(time.time() - began)
            with out.open("a", newline="") as file:
                csv.DictWriter(file, COLUMNS, lineterminator="\n").writerow(row)
            del running[number]


def main():
    """One start, or a queue of them."""
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--one", type=int, help="follow this start, and print its row")
    parser.add_argument("--bits", type=int, help="the bits of the first try, in place of 160")
    parser.add_argument("--queue", type=Path, help="a file of start numbers")
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--cap", type=int, help="the most runs at once, over all copies")
    parser.add_argument("--seconds", type=int, default=10800, help="longest time for one start")
    parser.add_argument("--out", type=Path, help="the table that rows are added to")
    parser.add_argument("--logs", type=Path, help="where progress goes")
    given = parser.parse_args()
    if given.one is not None:
        print(json.dumps(one(given.one, given.seconds, given.logs, given.bits)))
        return
    many(given.queue, given.workers, given.seconds, given.out, given.logs, given.cap)


if __name__ == "__main__":
    main()
