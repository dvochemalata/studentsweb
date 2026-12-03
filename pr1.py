import pandas as pd
import matplotlib.pyplot as plt
data = {
    "Name": ["Amit", "Neha", "Raj", "Priya","Jayu"],
    "Marks": [80, 75, 90, 65,78]
  
}

df = pd.DataFrame(data)

print(df)
print(df["Marks"].min())
print(df["Marks"].max())
print(df["Marks"].mean())
df["Marks"].plot(kind="bar")
plt.show()
