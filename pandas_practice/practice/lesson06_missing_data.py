import pandas as pd
import numpy as np

information  = pd.DataFrame({
    "opponent" :["ali" , "reza" , "sam" , "omid" , "kian"] ,
    "score" : [6 , 4 , np.nan , 3 , 6 ],
    "unforced_errors" : [12, np.nan , 9 , 25 , 14],
    "first_serve_pct" : [50, 70, 80, np.nan, np.nan]
    
    
}, index = ["m1","m2","m3","m4","m5"  ])

how_many_isna = information.isna().sum() #pishbini : coulmns 2 = 1 coulmns 3 = 1 coulmns 4 = 2
all_isna = how_many_isna.sum()
#or
all_isna2 = information.isna().sum().sum()

#print(how_many_isna)
#print(all_isna)


what_isna = information["score"].isna()
find = np.where(what_isna == True , what_isna.index , np.nan) #pishbini : m3
#print(find)

drop = information.dropna()

#print(drop) #prediction : 1,4

nan_score = information.dropna(subset =["score"])
#print(nan_score) #prediction : 4,4


first_fillna = information["score"].fillna(0)
second_fillna = information["score"].fillna(information["score"].mean())

#print(first_fillna.mean()) #prediction : 3.8
#print(second_fillna.mean())#predicion : 4.75

erorr = information["score"] == np.nan # prediction خروجیرو نمیدونم ولی میدونم به ارور میخوریم چون   nan  خودش رو هم حساب نمیکنه به عنوان عدد پس احتمالا شاید بگه همچین ایتمی اصلا وجود نداره

print(erorr)

