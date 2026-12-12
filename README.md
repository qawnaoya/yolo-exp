# yolo-exp (Cookiecutter template)

Ultralytics YOLO + MLflow の実験用プロジェクトを生成するテンプレート。

```powershell
uvx cookiecutter K:\Projects\WID\Cookiecutter\yolo-exp
cd <project_slug>
uv sync
uv run scripts/train.py --name exp001
```

## 入力項目

| 項目 | 説明 |
| --- | --- |
| `project_name` | 表示名（例: `Helmet Detection`） |
| `project_slug` | ディレクトリ名 / パッケージ配布名（自動: `helmet-detection`） |
| `module_name` | Python モジュール名（自動: `helmet_detection`） |
| `python_version` | `.python-version` と `requires-python` |
| `torch_backend` | PyTorch の wheel index（`cu132` / `cu130` / `cu126` / `cpu`） |
| `yolo_model` | `configs/train.yaml` の初期モデル |
| `mlflow_experiment_name` | MLflow の実験名 |

## 生成後に自動で行うこと (hooks)

- `module_name` が Python の識別子として正しいか検証
- `.env.example` → `.env` をコピー
- `git init -b main`
