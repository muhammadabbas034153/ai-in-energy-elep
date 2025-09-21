import numpy as np
import pandas as pd

# Let's make FAKE electricity data for 1 day (96 readings every 15 mins)
np.random.seed(42)
fake_loads = np.random.uniform(0.5, 5.0, size=96)  # Random between 0.5 and 5 kW

# Save to CSV
df = pd.DataFrame({'timestamp': pd.date_range('2025-01-01', periods=96, freq='15min'),
                   'load_kw': fake_loads})
df.to_csv('data/fake_load.csv', index=False)

print("✅ Fake data saved to data/fake_load.csv!")
print(df.head())