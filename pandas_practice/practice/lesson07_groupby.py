import pandas as pd
import numpy as np

df = pd.DataFrame({
    "opponent": ["ali", "reza", "sam", "omid", "kian"],
    "surface": ["hard", "clay", "hard", "clay", "hard"],
    "score": [6, 4, 7, 3, 6],
    "unforced_errors": [12, 20, 9, 25, 14],
    "first_serve_pct": [50, 70, 80, 40, 90],
}, index=["m1", "m2", "m3", "m4", "m5"])


mean_un = df.groupby("surface")["unforced_errors"].mean() #prediction : clay == 22.5 hard = 11.6 type = series >> correct

#print(mean_un)

su_si = df.groupby("surface").size() #prediction : clay = 2  hard = 3 >> correct
#print(su_si)

ma_mi = df.groupby("surface")
max_min = ma_mi["first_serve_pct"].agg(["max" , "min"]) #prediction : shape : 2,2 type : dataframe >> correct

print(max_min.shape)
print(max_min.columns)

f_max = df.groupby("surface")["score"].mean()
f = f_max.max()
print(f)
print(f_max.idxmax())

#error1 = df.groupby("surface").mean()#prediction : value error  احتمالا چون ستونی ک بهش دادیم گرئه بندی کنه از نوع رشته هستش و نمیتونه میانگین یه رشته رو بگیره

#print(error1)

#error2 = df.groupby("surface") # prediction : همچین اتفاقی هم وی کد بالاتر اتفاق افتاد ولی فکر کنم در اصل گروه بندی میکنه برای خودش ولی چون محاسبه ای انجام نمیده چاپ نمیکنه

#print(error2)
print(df.dtypes)