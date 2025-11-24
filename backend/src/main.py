import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).parent
FILE = BASE_DIR / 'data' / 'blogdata.txt'

df = pd.read_csv(FILE, sep='\t')

print(df.iloc[0, 0])