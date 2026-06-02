import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("/Users/gogulakaushik/Desktop/expense_analysis_project_2/myme.csv")
print("\nExpense Analysis Project")
print(df)
total_ex=df["Amount"].sum()
print("\nTotal Expenses:", total_ex)
highest_ex=df["Amount"].max()
print("\nHighest Expense:", highest_ex)
lowest_ex=df["Amount"].min()
print("\nLowest Expense:", lowest_ex)
avg_ex=round(df["Amount"].mean(),2)
print("\nAverage Expense:", avg_ex)
category_ex=df.groupby("Category")["Amount"].sum()
print("\nCategory-wise Expenses:", category_ex)
payment_ex=df.groupby("PaymentMode")["Amount"].sum()
print("\nPayment Method-wise Expenses:", payment_ex)
category_ex.plot(kind="pie", title="Category-wise Expenses", autopct="%1.1f%%")
plt.show()




