import pandas as pd
import numpy as np

information  = pd.DataFrame({
    "opponent" :["ali" , "reza" , "sam" , "omid" , "kian"] ,
    "score" : [6 , 4 , 7 , 3 , 6 ],
    "unforced_errors" : [12, 20 , 9 , 25 , 14],
    "first_serve_pct" : [50, 70, 80, 40, 90]
    
}, index = ["m1","m2","m3","m4","m5"  ])


information["error_ratio"] = information["unforced_errors"] / information["score"] #Prediction : 8.3 >> correct

print(information)

information["high_serve"] = information["first_serve_pct"] > 75 # Prediction : 2 >> correct
print(information["high_serve"].sum())

min_data = information["score"].mean()

information["result"] = np.where(information["score"] > min_data , "above" , "below") #Prediction : 2 >> correct

print(information)

information["surface"] = "hard"

information.drop(columns=["surface"]) # Prediction : # Prediction: surface gets removed >> Actual: still there, result was not assigned back
print(information.columns)

#information["new_colums"] = [1,2,3] # Prediction : value error >> correct
#print(information)

#information["new_colums2"] = pd.Series([1,2,3,4,5]) # Prediction : an error >> Actual: no error, whole column is NaN
# Why: Series aligns by index labels (0..4), not position, so nothing matches m1..m5
#print(information)
