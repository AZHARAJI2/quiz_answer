import pandas as pd
import numpy as np

data = {
    "Transaction_ID": [1001, 1002, 1003, 1004, 1005, 1006],
    "Customer_Name": ["Ahmed Ali", "Sara Omar", "Ali Saleh", "Nada Hassan", "Omar Khalid", "Ahmed Ali"],
    "Age": [28, np.nan, 35, 42, np.nan, 28],
    "Email": ["ahmed@mail.com", "sara@mail.com", np.nan, "nada@mail.com", "omar@mail.com", "ahmed@mail.com"],
    "Join_Date": ["2025-01-10", "2025-02-15", "2025-03-20", np.nan, "2025-05-05", "2025-01-10"],
    "Total_Purchase": [250, 300, 150, 400, np.nan, 250]
}

df = pd.DataFrame(data)


# answer q1
df["Join_Date"] = pd.to_datetime(df["Join_Date"], errors="coerce")

# answer q2
row = df[df.isnull().sum(axis=1) > 1]
print(" الصفوف التي تحتوي على أكثر من قيمة فارغة:")
print(row, "\n")

# answer q3
print(" معلومات الجدول:")
print(df.info(), "\n")

# answer q4
print(" عدد القيم الفارغة في كل عمود:")
print(df.isnull().sum(), "\n")

# answer q5
print(" الصفوف التي العمر أقل من 30:")
print(df[df["Age"] < 30], "\n")

# answer q6
no_nu = df.dropna()
print(" عدد الصفوف المتبقية بعد حذف أي صف فيه قيمة فارغة:", len(no_nu), "\n")

# answer q7
df["Age"].fillna(df["Age"].mean(), inplace=True)

# answer q8
df["Total_Purchase"].fillna(0, inplace=True)

# answer q9
no_dup = df.drop_duplicates()

# answer q10
print("الصفوف المكررة قبل الحذف:")
print(df[df.duplicated()], "\n")

df.drop_duplicates(inplace=True)

print(" الجدول بعد التنظيف:")
print(df)