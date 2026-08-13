import pandas as pd 
import matplotlib.pyplot as plt 

df=pd.read_csv("student_marks.csv")

x=range(len(df["Student"]))
width=0.6

plt.bar([i- width/2 for i in x ], df["Python"], width=width, label="python")
plt.bar([i+width/2 for i in x], df["Math"], width=width,  label="Math")

plt.xticks(x, df["Student"])
plt.xlabel("Students")

plt.ylabel("Marks")

plt.title("Python vs Math Marks")

plt.legend()

plt.show()

