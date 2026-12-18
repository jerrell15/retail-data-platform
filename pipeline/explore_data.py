import glob
import os
import pandas as pd

files = sorted(glob.glob("data/*.csv"))

for path in files:
    df = pd.read_csv(path)
    name = os.path.basename(path)
    print("=" * 70)
    print(name)
    print(f"rows: {len(df):,}   columns: {len(df.columns)}")
    print(f"fully duplicated rows: {df.duplicated().sum():,}")
    nulls = df.isnull().sum()
    nulls = nulls[nulls > 0]
    if nulls.empty:
        print("nulls: none")
    else:
        print("columns with nulls:")
        for col, n in nulls.items():
            print(f"   {col}: {n:,} ({n / len(df):.1%})")
    print("column types:")
    for col, dtype in df.dtypes.items():
        print(f"   {col}: {dtype}")