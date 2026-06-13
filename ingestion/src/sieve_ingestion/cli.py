"""Ingestion CLI.

Usage:
    python -m sieve_ingestion.cli github --limit 100
    python -m sieve_ingestion.cli hn --months 12
    python -m sieve_ingestion.cli all
"""

import typer
from rich.console import Console

app = typer.Typer(help="Sieve candidate ingestion.")
console = Console()


@app.command()
def github(limit: int = typer.Option(100, help="Max candidates to fetch")) -> None:
    """Fetch candidates from GitHub by walking popular AI/SDE repo contributors."""
    console.print(f"[bold]Ingesting {limit} GitHub candidates...[/bold]")
    # TODO: implement using sieve_ingestion.github.walker
    raise NotImplementedError("Implement in Week 1, Days 1-2")


@app.command()
def hn(months: int = typer.Option(12, help="Months of HN threads to ingest")) -> None:
    """Fetch candidates from HN Who Wants to Be Hired threads."""
    console.print(f"[bold]Ingesting HN candidates from last {months} months...[/bold]")
    # TODO: implement using sieve_ingestion.hn.algolia_client
    raise NotImplementedError("Implement in Week 1, Days 3-4")


@app.command()
def all(limit: int = typer.Option(2000, help="Total candidate target")) -> None:
    """Run the full ingestion pipeline: GitHub + HN, build fingerprints, embed, index."""
    console.print(f"[bold]Running full ingestion (target: {limit} candidates)...[/bold]")
    # TODO: orchestrate github + hn + fingerprint + embed + write
    raise NotImplementedError("Implement in Week 1, Days 5-7")


if __name__ == "__main__":
    app()
