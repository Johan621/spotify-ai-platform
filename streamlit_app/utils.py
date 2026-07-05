from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

DATASET = ROOT / "datasets" / "processed" / "final_dataset.csv"

SKIP_MODEL = ROOT / "models" / "skip_predictor.pkl"

RECOMMENDER = ROOT / "models" / "recommender.pkl"

RECOMMENDER_SCALER = ROOT / "models" / "recommender_scaler.pkl"