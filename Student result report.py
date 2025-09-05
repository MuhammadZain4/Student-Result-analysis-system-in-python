import pandas as pd

df = pd.read_csv("student_results.csv")

df['Total_Marks'] = 100
df['Percentage'] = df['marks'] / df['Total_Marks'] * 100

df['Grade'] = pd.cut(df['Percentage'],
                     bins=[0, 50, 60, 70, 80, 90, 100],
                     labels=['F', 'D', 'C', 'B', 'A', 'A+'])

df

top_5 = df.sort_values(by='Percentage', ascending=False).head(5)
top_5[['name', 'roll_no', 'subject', 'Percentage', 'Grade']]

df.to_csv('Final_Results.csv', index=False)
