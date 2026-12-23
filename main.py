"""Анализ журнала команд: python main.py [файл.csv] [--out папка]."""
import argparse
from pathlib import Path

from src.export import write_results
from src.journal import read_journal
from src.metrics import group_metrics

HERE = Path(__file__).resolve().parent


def run(source, folder):
    records, rejected = read_journal(source)
    overall, groups = group_metrics(records)
    return write_results(folder, overall, groups, rejected)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="?", type=Path,
                        default=HERE / "data/log.csv")
    parser.add_argument("--out", type=Path, default=HERE / "output")
    args = parser.parse_args()
    try:
        print(run(args.csv, args.out))
    except (ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
