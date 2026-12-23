import pandas as pd
import numpy as np

information  = pd.DataFrame({
    "opponent" :["ali" , "reza" , "sam" , "omid" , "kian"] ,
    "score" : [6 , 4 , np.nan , 3 , 6 ],
    "unforced_errors" : [12, np.nan , 9 , 25 , 14],
    "first_serve_pct" : [50, 70, 80, np.nan, np.nan]
    
    
}, index = ["m1","m2","m3","m4","m5"  ])

how_many_isna = information.isna().sum() #pishbini : coulmns 2 = 1 coulmns 3 = 1 coulmns 4 = 2 >> correct
all_isna = how_many_isna.sum()
#or
all_isna2 = information.isna().sum().sum()

print(how_many_isna)
print(all_isna)
print(all_isna2)

what_isna = information["score"].isna()
find = np.where(what_isna == True , what_isna.index , np.nan) #pishbini : m3 >>  correct >> # np.where returns 5 items (only m3 is real); simpler: information.index[what_isna]
print(find)

drop = information.dropna()

print(drop) #prediction : 1,4

nan_score = information.dropna(subset =["score"])
print(nan_score) #prediction : 4,4  >> correct


first_fillna = information["score"].fillna(0)
second_fillna = information["score"].fillna(information["score"].mean())

print(first_fillna.mean()) #prediction : 3.8 >> correct
print(second_fillna.mean())#predicion : 4.75 >> correct

#erorr = information["score"] == np.nan # Prediction: an error >> no error, all False

#print(erorr)

