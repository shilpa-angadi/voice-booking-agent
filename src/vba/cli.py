"""Command line: parse one utterance, or run the slot-filling eval."""

from __future__ import annotations

import sys

import typer

from vba.evaluate import run_eval
from vba.gate import check_gate
from vba.parse import parse_booking

app = typer.Typer(add_completion=False, help="Parse a natural-language booking request into slots.")


@app.callback()
def main() -> None:
    """Keyless slot-filling parser for reservation requests."""


@app.command()
def parse(text: str) -> None:
    """Parse one utterance and print the filled slots."""
    b = parse_booking(text)
    typer.echo(f"party_size: {b.party_size}")
    typer.echo(f"day:        {b.day}")
    typer.echo(f"time:       {b.time}")


@app.command()
def eval(check: bool = False) -> None:
    """Score slot filling against gold over the labelled utterances."""
    report = run_eval()
    gate = check_gate(report)
    typer.echo(gate.reason)
    for m in report.misses:
        typer.echo(f"  miss [{m.slot}] gold={m.gold!r} pred={m.predicted!r}  <- {m.text!r}")
    if check:
        typer.echo(f"GATE: {'PASS' if gate.passed else 'FAIL'}")
        if not gate.passed:
            sys.exit(1)


if __name__ == "__main__":
    app()
