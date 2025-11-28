import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler, MinMaxScaler

np.random.seed(42)

data = {
    'age': [25, 35, 45, 55, 65],
    'income': [30000, 50000, 70000, 90000, 110000],
    'score': [5.5, 7.2, 8.9, 6.3, 9.1]
}
df = pd.DataFrame(data)

print("Original Data:")
print(df)

standard_scaler = StandardScaler()
X_standard = standard_scaler.fit_transform(df)

minmax_scaler = MinMaxScaler()
X_minmax = minmax_scaler.fit_transform(df)

print("\nStandardScaler Output:")
print(pd.DataFrame(X_standard, columns=df.columns))
print("\nMean:", X_standard.mean(axis=0))
print("Std:", X_standard.std(axis=0))

print("\nMinMaxScaler Output:")
print(pd.DataFrame(X_minmax, columns=df.columns))
print("\nMin:", X_minmax.min(axis=0))
print("Max:", X_minmax.max(axis=0))
