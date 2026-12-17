import pandas as pd

information = information = pd.DataFrame({
    "opponent" :["ali" , "reza" , "sam" , "omid" , "kian"] ,
    "score" : [6 , 4 , 7 , 3 , 6 ],
    "unforced_errors" : [12, 20 , 9 , 25 , 14],
    "first_serve_pct" : [50, 70, 80, 40, 90]
    
}, index = ["m1","m2","m3","m4","m5" ])


getting_number = information[information["score"] > 5 ] 
print(getting_number.shape) #Prediction: 3,1 >> actual : 3,4
print(getting_number)
getting_number1 = information["score"] > 5 
print(getting_number1)




#getting_number2 = information[information["score"] > 5  & information["unforced_errors"] < 15]
#getting_number2 = information[information["score"] > 5  and information["unforced_errors"] < 15]

#print(getting_number2) 

getting_number3 = information[(information["score"] < 4 ) | (information["first_serve_pct"]  >= 90)] # Prediction: m1, m3, m5 >> Actual: m4, m5 

print(getting_number3)

#getting_number4 = information[(information["score"] < 4 ) and (information["first_serve_pct"]  >= 90)]

#print(getting_number4) # Prediction: value error >> correct

min_data = information["score"].mean()


getting_number5 = information.loc[information ["score"] > min_data , ["score" ,"opponent"]]
print(getting_number5)
getting_number6 = information["score"] > min_data
print(getting_number6.sum()) # Prediction: 0 (all False) >> Actual: 3
print(getting_number6)

getting_number7 = information[~(information["score"] > 5) ]
print(getting_number7) # Prediction: (2, 4) >> correct