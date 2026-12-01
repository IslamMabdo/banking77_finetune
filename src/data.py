
from sklearn.model_selection import train_test_split
from datasets import load_dataset
import json
from pathlib import Path
from .config import DATASET_NAME, ID2LABEL_PATH, SEED, VAL_SIZE


def load_train_val_data():
    ds = load_dataset(DATASET_NAME)
    df_train = ds["train"].to_pandas()
    df_train['norm_text'] = df_train['text'].str.strip().str.lower()
    df_train_clean = df_train.drop_duplicates(subset="norm_text")[
        ["text", "label"]].copy()
    df_train_clean["text"] = df_train_clean["text"].str.strip()
    assert df_train_clean["text"].ne("").all()
    df_train_clean = df_train_clean.reset_index(drop=True)
    x_train_raw, x_val_raw, y_train_raw, y_val_raw = train_test_split(
        df_train_clean['text'], df_train_clean['label'], test_size=VAL_SIZE, random_state=SEED, stratify=df_train_clean['label'])
    x_train, x_val = x_train_raw.tolist(), x_val_raw.tolist()
    y_train, y_val = y_train_raw.to_numpy(
        dtype="int32"), y_val_raw.to_numpy(dtype="int32")
    label_names = ds["train"].features["label"].names
    id2label = {str(i): name for i, name in enumerate(label_names)}
    return x_train, x_val, y_train, y_val, id2label


def save_id2label(id2label, path=ID2LABEL_PATH):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(id2label, f, indent=2)


if __name__ == "__main__":
    x_train, x_val, y_train, y_val, id2label = load_train_val_data()
    print(len(x_train), len(x_val), len(id2label))
    save_id2label(id2label, ID2LABEL_PATH)
