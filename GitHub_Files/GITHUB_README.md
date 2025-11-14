# AI/ML 30 Project Starter Templates

This repository contains **30 AI/ML/GenAI/MLOps starter projects** designed and organized for a senior-level portfolio. Each project includes a starter notebook, training script, API stub, and README to help you build production-ready artifacts quickly.

## Repository Contents
- 30 project folders (01_Customer_Churn_Prediction ... 30_Production_RAG_System)
- Each project has: `notebooks/`, `src/`, `api/`, `data/`, `models/`, `README.md`

## Quick Start
1. Unzip the project repo into your workspace.
2. Create a Python virtual environment and activate it.
```bash
python -m venv .venv
source .venv/bin/activate    # Windows: .\.venv\Scripts\activate
pip install -r requirements.txt
```
3. Open the starter notebook under `notebooks/` for the project you want to work on.
4. Train using `python src/train.py --config config.yml`
5. Serve (if available): `uvicorn api.app:app --reload --port 8000`

## Recommended Workflow
1. Pick 1 project, complete EDA and baseline model.
2. Add model training script, save artifacts in `models/`.
3. Create a FastAPI wrapper in `api/` for inference.
4. Add architecture diagram and writeup to README.
5. Push to GitHub with frequent commits for your activity graph.

## Contact
Arella Vinayaka Rao — AI & RPA Solution Architect
Email: Vinayakrocks04@gmail.com
