import pandas as pd
from sklearn.model_selection import train_test_split, cross_val_score
from datasets import load_dataset


def load_train_val_data():
    ds = load_dataset("PolyAI/banking77")
    df_train = ds["train"].to_pandas()
    whitespace_rows = df_train[df_train['text'].str.strip().eq('')]
    df_train['norm_text'] = df_train['text'].str.strip().str.lower()
    df_train_clean = df_train.drop_duplicates(subset="norm_text")[
        ["text", "label"]].copy()
    df_train_clean["text"] = df_train_clean["text"].str.strip()
    df_train_clean = df_train_clean.reset_index(drop=True)
    x_train, x_val, y_train, y_val = train_test_split(
        df_train_clean['text'], df_train_clean['label'], test_size=0.2, random_state=42, stratify=df_train_clean['label'])
    return x_train, x_val, y_train, y_val
