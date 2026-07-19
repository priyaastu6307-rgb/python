# python
#Objective: Build a simple Python script that reads an Excel file, cleans messy data, removes duplicate rows, fills missing values, trims extra spaces, standardizes text, and saves a cleaned Excel file.
import pandas as pd
df=pd.read_excel('messy_data.xlsx')
df=df.drop_duplicates()
df['Name']=df['Name'].str.strip().str.title()
df=df.fillna('Not Available')
df.to_excel('cleaned_data.xlsx',index=False)
