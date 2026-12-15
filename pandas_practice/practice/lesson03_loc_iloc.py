import pandas as pd

information = pd.DataFrame({
    "opponent" :["ali" , "reza" , "sam" , "omid" , "kian"] ,
    "score" : [6 , 4 , 7 , 3 , 6 ],
    "unforced_errors" : [12, 20 , 9 , 25 , 14],
    "first_serve_pct" : [50, 70, 80, 40, 90]
    
}, index = ["m1","m2","m3","m4","m5" ])


#print(information.loc["m3"]) #pishbini یه سری میده بهم که کلا اعداد برچسب  ام 3 رو به صورت ستون مینویسه

#print(information.iloc[2])   #pishbini پیش بینی من در اینجا مثل بالایی هست

slice_1 = information.loc["m2" : "m4"]
slice_2 = information.iloc[1:4]

#print(slice_1,slice_2)

#print(slice_1.shape) #pishbini : 5,3 و محتواشون دقیقا یکیه
#print(slice_2.shape) #pishbini : 5,3 و محتواشون دقیقا با بالاهم یکیه

get_score = information.loc["m2" , "score"] #pishbini : یک عدد ساده به نظرم خواهد بود چون به هر حال مشخص کردم تز تیم برچسب مقدار این ستون رو بده و به نظرم یه عدد شاده باید باشه

#print(type(get_score)) # نوعش هم int  بود

getting_special_value = information.loc["m1" :  , ["opponent" , "first_serve_pct"] ]
getting_special_value2 = information.iloc[0:3 , 1:3]


print(getting_special_value2) # pishbini :  شکل خروجی دیتا فریم خواهد بود با شکل سه سطر و 2 ستون یعنی 3,2


