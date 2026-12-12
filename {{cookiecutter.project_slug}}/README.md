# {{ cookiecutter.project_name }}

{{ cookiecutter.description }}

## セットアップ

```powershell
uv sync                     # PyTorch ({{ cookiecutter.torch_backend }}) / Ultralytics / MLflow をインストール
uv run python -c "import torch; print(torch.cuda.is_available())"
```

`.env` は生成時に `.env.example` からコピーされます（git 管理外）。

## 学習

```powershell
uv run scripts/train.py --name exp001
uv run scripts/train.py --name exp002 epochs=50 batch=8 data=data/my_dataset.yaml
```

- ハイパーパラメータの既定値は `configs/train.yaml`
- 学習結果（重み・グラフ）は `outputs/<name>/`
- パラメータ・メトリクス・成果物は MLflow に記録（実験名: `{{ cookiecutter.mlflow_experiment_name }}`）

## MLflow UI

```powershell
uv run mlflow ui --backend-store-uri sqlite:///mlflow/mlflow.db
```

http://127.0.0.1:5000 を開く。

## ディレクトリ構成

| パス | 用途 |
| --- | --- |
| `configs/` | 学習設定 YAML |
| `data/` | データセット（git 管理外） |
| `mlflow/` | MLflow のトラッキング DB と artifacts（git 管理外） |
| `notebooks/` | 分析用ノートブック |
| `outputs/` | Ultralytics の学習出力（git 管理外） |
| `scripts/` | 実行スクリプト |
| `src/{{ cookiecutter.module_name }}/` | 共通コード |
