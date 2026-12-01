import pandas as pd 
import matplotlib.pyplot as plt

DataFream = pd.read_csv("students.csv")

print(DataFream.head())
print(DataFream.shape)
print(DataFream.isnull().sum())

score = DataFream["Score"].mean()
print(score)


DataFream["Score"] = DataFream["Score"].fillna(score)
print(DataFream)


print("Avrege score : ", DataFream["Score"].mean())
print("Avrege StudyHours : ", DataFream["StudyHours"].mean())



plt.bar(DataFream["Name"],DataFream["Score"],color="green",width=0.5)
plt.title("Student Exam Score !!")
plt.xlabel("Student")
plt.ylabel("Name")
plt.ylim(0,100)
plt.show()

