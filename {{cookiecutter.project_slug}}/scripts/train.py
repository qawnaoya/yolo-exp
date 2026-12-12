"""Train YOLO with MLflow tracking.

Usage:
    uv run scripts/train.py --config configs/train.yaml --name exp001 epochs=50 batch=8
"""

from __future__ import annotations

import argparse
import os
from datetime import datetime
from pathlib import Path

import yaml
from ultralytics import YOLO, settings

from {{ cookiecutter.module_name }}.tracking import PROJECT_ROOT, setup_mlflow


def parse_overrides(items: list[str]) -> dict:
    """Parse `key=value` overrides (values are YAML-typed)."""
    out = {}
    for item in items:
        key, _, value = item.partition("=")
        out[key] = yaml.safe_load(value)
    return out


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", type=Path, default=PROJECT_ROOT / "configs" / "train.yaml")
    parser.add_argument("--name", default=datetime.now().strftime("%Y%m%d-%H%M%S"))
    parser.add_argument("overrides", nargs="*", help="key=value pairs overriding the config")
    args = parser.parse_args()

    cfg = yaml.safe_load(args.config.read_text(encoding="utf-8")) or {}
    cfg.update(parse_overrides(args.overrides))

    if not settings["mlflow"]:
        settings.update({"mlflow": True})
    setup_mlflow()
    os.environ["MLFLOW_RUN"] = args.name  # run name shown in the MLflow UI

    model = YOLO(cfg.pop("model"))
    model.train(project=str(PROJECT_ROOT / "outputs"), name=args.name, **cfg)


if __name__ == "__main__":
    main()
