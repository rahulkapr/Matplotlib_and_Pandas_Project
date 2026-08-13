import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv("netflix_titles.csv")

counts=(df["type"].value_counts())

plt.pie(counts, labels=counts.index, autopct="%1.1f%%")

plt.title("Movies vs TV Shows")
plt.legend(loc="best")
plt.show()