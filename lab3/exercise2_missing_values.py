import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer

np.random.seed(42)

data = {
    'age': [25, np.nan, 45, 55, 65],
    'income': [30000, 50000, np.nan, 90000, 110000],
    'score': [5.5, 7.2, 8.9, np.nan, 9.1]
}
df = pd.DataFrame(data)

print("Original Data with Missing Values:")
print(df)

imputer = SimpleImputer(strategy='mean')
df_imputed = pd.DataFrame(imputer.fit_transform(df), columns=df.columns)

print("\nData After Imputation (mean strategy):")
print(df_imputed)

scaler = StandardScaler()
df_scaled = pd.DataFrame(scaler.fit_transform(df_imputed), columns=df.columns)

print("\nData After Scaling:")
print(df_scaled)
