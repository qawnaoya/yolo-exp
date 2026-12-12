"""MLflow setup shared by training scripts.

Ultralytics' built-in MLflow callback reads MLFLOW_TRACKING_URI / MLFLOW_EXPERIMENT_NAME
from the environment. This module loads .env, normalizes paths to absolute ones (so runs
work from any cwd), and pre-creates the experiment so artifacts land in mlflow/artifacts.
"""

from __future__ import annotations

import os
from pathlib import Path

import mlflow
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[2]


def setup_mlflow() -> str:
    """Configure MLflow from .env and return the experiment name."""
    load_dotenv(PROJECT_ROOT / ".env")

    uri = os.environ.get("MLFLOW_TRACKING_URI", "sqlite:///mlflow/mlflow.db")
    prefix = "sqlite:///"
    if uri.startswith(prefix) and not Path(uri[len(prefix):]).is_absolute():
        db_path = PROJECT_ROOT / uri[len(prefix):]
        db_path.parent.mkdir(parents=True, exist_ok=True)
        uri = prefix + db_path.as_posix()
    os.environ["MLFLOW_TRACKING_URI"] = uri
    mlflow.set_tracking_uri(uri)

    experiment_name = os.environ.get("MLFLOW_EXPERIMENT_NAME", "{{ cookiecutter.mlflow_experiment_name }}")
    os.environ["MLFLOW_EXPERIMENT_NAME"] = experiment_name

    if mlflow.get_experiment_by_name(experiment_name) is None:
        artifact_root = Path(os.environ.get("MLFLOW_ARTIFACT_ROOT", "mlflow/artifacts"))
        if not artifact_root.is_absolute():
            artifact_root = PROJECT_ROOT / artifact_root
        artifact_root.mkdir(parents=True, exist_ok=True)
        mlflow.create_experiment(
            experiment_name,
            artifact_location=(artifact_root / experiment_name).as_uri(),
        )

    return experiment_name
