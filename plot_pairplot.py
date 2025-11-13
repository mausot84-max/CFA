"""Utility for visualising the demo dataset with a seaborn pairplot."""

from __future__ import annotations

import argparse
import pathlib

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def parse_args() -> argparse.Namespace:
    """Build the CLI used to control how the pairplot is rendered."""

    parser = argparse.ArgumentParser(
        description=(
            "Render a seaborn pairplot for the demo dataset."
            " Pass --output to save the figure instead of opening a window."
        )
    )
    parser.add_argument(
        "--data",
        default="ABC_FF.csv",
        help="Path to the CSV file to load (defaults to the bundled ABC_FF.csv).",
    )
    parser.add_argument(
        "--output",
        help="Optional path to save the generated figure as an image file.",
    )
    parser.add_argument(
        "--show",
        action="store_true",
        help=(
            "Display the interactive window even after saving the plot."
            " Without this flag the script exits after writing the file."
        ),
    )
    return parser.parse_args()


def resolve_path(path: str | pathlib.Path) -> pathlib.Path:
    """Resolve *path* relative to this file when not absolute."""

    file_path = pathlib.Path(path)
    if file_path.is_absolute():
        return file_path
    if file_path.exists():
        return file_path.resolve()
    return pathlib.Path(__file__).resolve().parent / file_path


def render_pairplot(data_path: pathlib.Path) -> sns.axisgrid.PairGrid:
    """Load *data_path* and return the seaborn ``PairGrid`` instance."""

    df = pd.read_csv(data_path, parse_dates=True, index_col=0)
    sns.set_theme(style="ticks")
    return sns.pairplot(df)


def main() -> None:
    args = parse_args()
    data_path = resolve_path(args.data)
    if not data_path.exists():
        raise SystemExit(f"Could not find data file: {data_path}")

    grid = render_pairplot(data_path)

    if args.output:
        output_path = pathlib.Path(args.output)
        if not output_path.is_absolute():
            output_path = pathlib.Path.cwd() / output_path
        output_path.parent.mkdir(parents=True, exist_ok=True)
        grid.fig.savefig(output_path, bbox_inches="tight")
        print(f"Pairplot saved to {output_path}")

        if not args.show:
            plt.close(grid.fig)
            return

    plt.show()


if __name__ == "__main__":
    main()
