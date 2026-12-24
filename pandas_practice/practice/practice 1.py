import pandas as pd

information = pd.DataFrame({
    "opponent" :["ali" , "reza" , "sam" , "omid" , "kian"] ,
    "score" : [6 , 4 , 7 , 3 , 6 ],
    "unforced_errors" : [12, 20 , 9 , 25 , 14],
    "first_serve_pct" : [50, 70, 80, 40, 90]
    
}, index = ["m1","m2","m3","m4","m5" ])

new_row = pd.DataFrame({
    "opponent" : ['amir'],
    "score" : [1],
    "unforced_errors" : [16],
    "first_serve_pct" : [80]
    
} , index=["m6"])

s1 = pd.concat([information,new_row])
print(s1)

print(s1["score"]) 
print(s1.shape) 
print(s1.index) 



