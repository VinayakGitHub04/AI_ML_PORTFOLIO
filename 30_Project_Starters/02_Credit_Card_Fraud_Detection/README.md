# 02 Credit Card Fraud Detection

Build a fraud classification model using XGBoost with anomaly detection and integrated model monitoring.

## Tech Stack
- Python 3.11+
- scikit-learn / PyTorch / Transformers (as needed)
- LangChain, FAISS / Chroma (for RAG projects)
- FastAPI (for serving), Docker (for deployment)

## Project Structure
```
02_Credit_Card_Fraud_Detection/
├── data/              # raw and processed data
├── notebooks/         # exploratory notebooks
├── src/               # source code (train, predict, utils)
├── models/            # saved model artifacts
├── api/               # FastAPI app for serving
├── requirements.txt
└── README.md
```

## How to run (local)
1. Create environment
```bash
python -m venv .venv
source .venv/bin/activate   # or .\.venv\Scripts\activate on Windows
pip install -r requirements.txt
```
2. Run notebook or training script:
```bash
jupyter notebook
# or
python src/train.py --config config.yml
```
3. Serve (if applicable):
```bash
cd api
uvicorn app:app --reload --port 8000
```

## Starter tasks
- [ ] Place dataset in `data/raw/`
- [ ] Implement `src/train.py` (skeleton included)
- [ ] Add evaluation metrics and save model to `models/`
- [ ] Document results in `notebooks/`

## Notes
This is a starter template. Replace sections as per project specifics.
