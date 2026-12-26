import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import re

df = pd.read_csv("Data/AmesHousing_m.csv")

col1 = "Property Area per Sale Dollar (SF/$)"
col2 = "Uncovered Land Area (SF)"

df[[col1, col2]] = df[[col1, col2]].fillna(0)

# Option 1: Scalar dot product using Series (recommended)
dot_scalar = df[col1].dot(df[col2])

print(df)

result = df[col1] * df[col2]

print(result)



# ax = df[["Uncovered Land Area (SF)"]].plot(

#     style="o",
#     markersize=5,
#     alpha=0.7,
# )
# ax.set_xlabel("Property Index")
# ax.set_ylabel("Ratio Value")
# ax.set_title("Uncovered Land Area (SF)")
# plt.show()

# dfs = df.sample(frac=1, random_state=586).copy()

# dfs = dfs.sort_values(by="Order")

# print(dfs)

# ax = dfs[["Uncovered Land Area (SF)"]].plot(

#     style="o",
#     markersize=5,
#     alpha=0.7,
# )
# ax.set_xlabel("Property Index")
# ax.set_ylabel("Ratio Value")
# ax.set_title("Area Ratios Across Properties")
# plt.show()

# print("\n"*5)
import numpy as np

df["Index"] = np.arange(len(df))

print(df[["Order", "Uncovered Land Area (SF)"]].corr())  


fig, ax = plt.subplots(1, 2, figsize=(15, 5))

ax[0].scatter(df.index, df["Uncovered Land Area (SF)"], s=8)
ax[0].set_title("Original Order Uncovered Land Area (SF)")


shuffled = df.sample(frac=1, random_state=42)

ax[1].scatter(range(len(shuffled)), shuffled["Uncovered Land Area (SF)"], s=8)
ax[1].set_title("Shuffled Order Uncovered Land Area (SF)")

plt.show()