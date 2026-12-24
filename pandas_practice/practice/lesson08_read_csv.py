import pandas as pd
from pathlib import Path

path = Path(__file__).parent /"information_lesson8.csv"
d = pd.read_csv(path )


#print(d) #prediction : 10,6
#print(d.head(3)) #prediction : ali , reza , sam
#print(d.tail(2)) #prediction : seaad , babak
#d.info() #prediction : opponent : str surface : str unforced_errors : int64 first_serve_pct : float64(idk) won = str
#print(d.describe()) #prediction : count = 10 score = 4.6
#print(d.value_counts("surface"))
#print(d.value_counts(normalize=True))

e = pd.read_csv(path, index_col="opponent")
x = e.loc["sam"]
#print(x)

#Path1 = Path(__file__).parent /"information.csv"
#r = pd.read_csv(Path1)

y = d.to_csv("out.csv" , index=False)
print(y)

out_again = Path(__file__).parent /"out.csv"
d.to_csv("out.csv")
a = pd.read_csv(out_again)
print(a.columns)

