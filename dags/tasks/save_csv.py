import pandas as pd
import os

def save_csv(data, path):
    df = pd.DataFrame(data)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    df.to_csv(path, index=False)
    print(f"[INFO] Saved {len(df)} records to {path}")