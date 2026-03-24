import pandas as pd
import numpy as np

# Let's try to read it and check the columns
df = pd.read_csv('data/codigos_postales.csv')
print("Actual columns in df:", df.columns.tolist())

# Corrected column name
print(f"Count for 'Tipo de Asentamiento': {df['Tipo de Asentamiento'].count()}")
