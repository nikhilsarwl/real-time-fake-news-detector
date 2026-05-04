import pandas as pd  # pip install pandas

def load_raw_data(fake_path, true_path):
    fake = pd.read_csv(fake_path)
    true = pd.read_csv(true_path)

    fake["label"] = 0
    true["label"] = 1

    df = pd.concat([fake, true], ignore_index=True)
    df = df[["title", "text", "label"]].dropna()
    df = df.sample(frac=1, random_state=42).reset_index(drop=True)
    return df

if __name__ == "__main__":
    df = load_raw_data("data/raw/Fake.csv", "data/raw/True.csv")
    df.to_csv("data/processed/news.csv", index=False)
    print(f"Saved {len(df)} rows")
    print(df["label"].value_counts())