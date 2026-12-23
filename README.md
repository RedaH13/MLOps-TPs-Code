# MLOps Fraud Detection Platform

> End-to-end MLOps pipeline for fraud detection — from data versioning and model training to API serving and mobile apps.

---

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         MLOps Fraud Detection Platform                        │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│   ┌──────────┐     ┌──────────┐     ┌──────────┐     ┌──────────────┐      │
│   │  Data    │────▶│  Train   │────▶│  Track   │────▶│   Serve      │      │
│   │  (DVC)   │     │  (MLflow)│     │ (MLflow) │     │  (FastAPI)   │      │
│   └──────────┘     └──────────┘     └──────────┘     └──────┬───────┘      │
│                                                               │              │
│                    ┌──────────────────────────────────────────┘              │
│                    ▼                                                         │
│           ┌─────────────────┐                                                │
│           │  Mobile Apps    │                                                │
│           │  (Flutter/React)│                                                │
│           └─────────────────┘                                                │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 📁 Project Structure

```
tp-mlops/
├── Data & ML Tracking
│   ├── data/                    # Raw/processed datasets (DVC-tracked)
│   ├── mlartifacts/             # MLflow model registry (185MB - Git ignored)
│   ├── mlflow.db                # MLflow SQLite backend (Git ignored)
│   ├── models/                  # Trained models .pkl (Git ignored)
│   ├── dvc.yaml                 # DVC pipeline definition
│   ├── dvc.lock                 # DVC pipeline lock file
│   ├── params.yaml              # Training hyperparameters
│   └── .dvc/                    # DVC cache & config (cache/ Git ignored)
│
├── API Services
│   ├── tp10-api/                # TP10: Basic fraud API + mTLS certs
│   │   ├── .env                 # API_KEY (Git ignored)
│   │   ├── certs/               # mTLS certificates (Git ignored)
│   │   └── models/model.pkl     # Model artifact (Git ignored)
│   │
│   ├── tp11-projet/
│   │   ├── api/                 # TP11: Production FastAPI service
│   │   │   ├── api/main.py      # FastAPI app + endpoints
│   │   │   ├── models/model.pkl # Model artifact (Git ignored)
│   │   │   ├── .env             # API_KEY, CORS origins (Git ignored)
│   │   │   ├── Dockerfile       # Container build
│   │   │   └── requirements.txt # Python deps
│   │   │
│   │   └── app_fraude/          # Flutter mobile app (fraud detection UI)
│   │       ├── lib/main.dart    # Flutter entry point
│   │       ├── android/         # Android build config
│   │       ├── ios/             # iOS build config
│   │       └── build/           # Build artifacts (Git ignored)
│   │
│   └── fraude-api/              # Legacy fraud API
│       └── models/model.pkl     # Model artifact (Git ignored)
│
├── Mobile Apps
│   └── tp11-projet/app_mobile/  # React Native / Expo app
│       ├── node_modules/        # (Git ignored)
│       └── .expo/               # (Git ignored)
│
├── Orchestration & CI/CD
│   ├── workflows/               # GitHub Actions / Airflow DAGs
│   ├── nodered/                 # Node-RED flows for automation
│   └── src/                     # Shared Python utilities
│
├── Documentation
│   ├── MODEL_CARD.md            # Model documentation (performance, ethics)
│   ├── Comparison.jpg           # Model comparison visual
│   └── Saved_Model.jpg          # Model architecture diagram
│
└── Config
    ├── requirements.txt         # Root Python dependencies
    ├── pipeline.py              # Training pipeline script
    ├── flow_mlops.py            # MLOps flow definition
    ├── donnees.py               # Data loading utilities
    └── test_alias.py            # Test helpers
```

---

## Quick Start

### Prerequisites

- **Python 3.11+** with `uv` or `pip`
- **Docker** & **Docker Compose** (for API services)
- **Flutter 3.19+** (for `app_fraude`)
- **Node.js 20+** (for `app_mobile`)
- **DVC** (`pip install dvc[all]`)
- **MLflow** (`pip install mlflow`)

---

### 1. Clone & Setup Environment

```bash
git clone <your-repo-url>
cd tp-mlops

# Python virtual environment
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Install DVC & MLflow
pip install dvc[all] mlflow
```

### 2. Configure Secrets (Required)

Create `.env` files — **these are Git-ignored for security**:

```bash
# tp10-api/.env
API_KEY=your_tp10_api_key_here

# tp11-projet/api/.env
API_KEY=your_tp11_api_key_here
ORIGINES_WEB=http://localhost:8081,http://localhost:8082
```

> **Generate mTLS certs for tp10-api** (if needed):
>
> ```bash
> cd tp10-api
> openssl req -x509 -newkey rsa:2048 -keyout certs/server.key -out certs/server.pem -days 365 -nodes -subj "/CN=localhost"
> openssl req -x509 -newkey rsa:2048 -keyout certs/client.key -out certs/client.pem -days 365 -nodes -subj "/CN=client"
> ```

### 3. Pull Data & Models (DVC)

```bash
# Configure DVC remote (run once)
dvc remote add -d myremote s3://my-bucket/dvc-store  # or gs://, azure://, ssh://

# Pull data and model artifacts
dvc pull
```

### 4. Start MLflow Tracking Server

```bash
mlflow server --host 0.0.0.0 --port 5000 --backend-store-uri sqlite:///mlflow.db
# Open http://localhost:5000
```

### 5. Run API Services

#### TP11 API (FastAPI) — Recommended

```bash
cd tp11-projet/api
docker build -t fraud-api:tp11 .
docker run -p 8000:8000 --env-file .env fraud-api:tp11
# Or locally:
uvicorn api.main:app --reload --port 8000
```

#### TP10 API (with mTLS)

```bash
cd tp10-api
docker build -t fraud-api:tp10 .
docker run -p 8443:8443 --env-file .env -v $(pwd)/certs:/app/certs fraud-api:tp10
```

### 6. Run Mobile Apps

#### Flutter App (`app_fraude`)

```bash
cd tp11-projet/app_fraude
flutter pub get
flutter run -d chrome        # Web
flutter run -d android       # Android
flutter run -d ios           # iOS (macOS only)
```

#### React Native App (`app_mobile`)

```bash
cd tp11-projet/app_mobile
npm install
npx expo start               # Expo dev server
```

---

## ML Pipeline (DVC + MLflow)

### Train a New Model

```bash
# 1. Adjust hyperparameters
vim params.yaml

# 2. Run full pipeline (data prep → train → evaluate → register)
dvc repro

# 3. View results in MLflow UI
mlflow ui --port 5000
```

### Pipeline Stages (`dvc.yaml`)

| Stage | Command | Outputs |
| ------- | --------- | --------- |
| `prepare` | `python src/prepare.py` | `data/processed/` |
| `train` | `python pipeline.py` | `models/model.pkl` |
| `evaluate` | `python src/evaluate.py` | `reports/metrics.json` |
| `register` | `python src/register_model.py` | MLflow model registry |

### Model Registry (MLflow)

Models are logged to **MLflow** with:

- **Experiment**: `fraud-detection`
- **Metrics**: `roc_auc`, `precision`, `recall`, `f1`
- **Artifacts**: `model.pkl`, `signature`, `input_example`

```python
# Load production model from MLflow
import mlflow.pyfunc
model = mlflow.pyfunc.load_model("models:/fraud-detector/Production")
preds = model.predict(input_data)
```

---

## Docker Deployment

### Docker Compose (All Services)

```yaml
# docker-compose.yml (create at root)
version: '3.8'
services:
  mlflow:
    image: python:3.11-slim
    command: mlflow server --host 0.0.0.0 --port 5000 --backend-store-uri sqlite:///mlflow.db
    volumes: ["./mlflow.db:/mlflow.db"]
    ports: ["5000:5000"]

  api-tp11:
    build: ./tp11-projet/api
    env_file: ./tp11-projet/api/.env
    ports: ["8000:8000"]
    depends_on: [mlflow]

  api-tp10:
    build: ./tp10-api
    env_file: ./tp10-api/.env
    volumes: ["./tp10-api/certs:/app/certs"]
    ports: ["8443:8443"]
```

```bash
docker compose up -d
```

---

## Security & .gitignore Policy

**Never commit these (enforced by `.gitignore`):**

| Category | Patterns | Reason |
| ---------- | ---------- | -------- |
| **Secrets** | `.env*`, `*.pem`, `*.key`, `certs/` | API keys, TLS certs |
| **Models** | `mlartifacts/`, `models/*.pkl`, `*.skops`, `mlflow.db` | Large binary artifacts — use DVC/MLflow |
| **Build Artifacts** | `build/`, `.dart_tool/`, `node_modules/`, `dist/`, `__pycache__/` | Regeneratable, large |
| **Data** | `data/`, `reports/`, `*.knwf`, `*.jpg` | Large or sensitive — use DVC |

> **If you accidentally committed secrets:** Rotate them immediately and use `git filter-repo` or BFG Repo-Cleaner to purge history.

---

## Monitoring & Observability

- **MLflow UI**: `http://localhost:5000` — Experiments, models, artifacts
- **API Health**: `GET /health` on each service
- **Model Metrics**: Check `reports/metrics.json` after `dvc repro`
- **DVC Metrics**: `dvc metrics show` / `dvc metrics diff`

---

## Testing

```bash
# API tests
cd tp11-projet/api && pytest tests/ -v

# Flutter tests
cd tp11-projet/app_fraude && flutter test

# React Native tests
cd tp11-projet/app_mobile && npm test
```

---

## Model Card

See [MODEL_CARD.md](MODEL_CARD.md) for:

- Model performance (ROC-AUC, precision/recall by segment)
- Training data description & biases
- Ethical considerations & limitations
- Intended use cases

---

## Contributing

1. **Branch**: `feature/<short-name>` or `fix/<issue>`
2. **Commit**: Conventional commits (`feat:`, `fix:`, `chore:`)
3. **PR**: Include DVC/MLflow metric diffs if model changed
4. **Review**: Must pass CI (lint, tests, `dvc repro` dry-run)

---

## 🆘 Troubleshooting

| Issue | Solution |
| ------- | ---------- |
| `dvc pull` fails | Check `dvc remote list`, verify cloud credentials |
| `mlflow.db` locked | Ensure only one `mlflow server` process running |
| Flutter `build/` errors | `flutter clean && flutter pub get` |
| API `ModuleNotFoundError` | Rebuild Docker image or `pip install -r requirements.txt` |
| CORS errors | Verify `ORIGINES_WEB` in `tp11-projet/api/.env` matches your frontend origin |
