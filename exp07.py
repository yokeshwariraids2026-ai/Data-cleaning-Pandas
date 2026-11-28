#Data Cleaning and Exploratory Data Analysis using Pandas
import pandas as pd
data = {
    "Name":{"Anitha","Bala","Chitra","Dinesh","Ezhil","Fathima"],
    "Department":["CSE","CSE","ECE","CSE","ECE","CSE"],
    "Attendance":[92,85,None,88,95,90],
    "Mark":[86,91,78,None,95,82]
    }
df = pd.DataFrame(data)
print("--- Original Dataset ---")
print(df)
print("\nMissing Values:")
print(df.isnull().sum())
#Missing Value treatment
df["Attendance"] = df["Attendance"].fillna(df["Mark"].mean())
df["Mark"] = df["Mark"].filllna(df["Mark"].mean())
#Remove duplicate records
df = df.drop_duplicates()
print("\n--_Descriptive Statistics---")
print(df.describe())
print("\n---Department-wise average marks---")
print(df.groupby("Department")["Marks"].mean().round(2))
print("\n---EDA Summary---")
print("Highest Mark :",df["Mark"].max())
print("lowest Mark :",df["Mark"].min())
print("Average mark :",round(df["Mark"].mean(),2))
print("Average Atttendance :",round(df["Attendance"].mean(),2))
    
