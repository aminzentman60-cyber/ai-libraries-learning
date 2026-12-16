import pandas as pd

information = pd.DataFrame({
    "opponent" :["ali" , "reza" , "sam" , "omid" , "kian"] ,
    "score" : [6 , 4 , 7 , 3 , 6 ],
    "unforced_errors" : [12, 20 , 9 , 25 , 14],
    "first_serve_pct" : [50, 70, 80, 40, 90]
    
}, index = ["m1","m2","m3","m4","m5" ])


print(information.loc["m3"]) 

print(information.iloc[2])   

slice_1 = information.loc["m2" : "m4"]
slice_2 = information.iloc[1:4]

print(slice_1,slice_2)

print(slice_1.shape) 
print(slice_2.shape) 

get_score = information.loc["m2" , "score"] 

print(type(get_score)) 

getting_special_value = information.loc["m1" :  , ["opponent" , "first_serve_pct"] ]
getting_special_value2 = information.iloc[0:3 , 1:3]


print(getting_special_value2) 


