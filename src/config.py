
from pathlib import Path


ARTIFACTS_DIR = Path("artifacts")
ID2LABEL_PATH = ARTIFACTS_DIR / "id2label.json"


# data.py variables

DATASET_NAME = "PolyAI/banking77"
SEED = 42
VAL_SIZE = 0.2


# train.py variables
MODEL_PRESET = "distil_bert_base_en_uncased"
NUM_CLASSES = 77
SEQ_LENGTH = 128
ACTIVATION = None
DROPOUT = 0.1
BATCH_SIZE = 32
