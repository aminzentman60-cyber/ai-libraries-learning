import pandas as pd
from pathlib import Path

path = Path(__file__).parent /"information_lesson8.csv"
d = pd.read_csv(path )


print(d.shape) #prediction : 10,6 >> correct
print(d.head(3)) #prediction : ali , reza , sam >> correct
print(d.tail(2)) #prediction : seaad , babak >> correct
d.info() #prediction : opponent : str , surface : str , unforced_errors : int64 , first_serve_pct : float64  , won = str >> coorect
print(d.describe()) # prediction: count = 10, score mean = 4.6 >> actual: first_serve_pct count = 9, mean = 5.1 (count skips NaN)
get_value_counts = d.value_counts("surface")
print(get_value_counts)# prediction : hard = 4 clay = 4 grass =2 >> correct
print(d.value_counts("surface" , normalize=True)) # prediction hard : 40% , clay = 40% , grass = 20%

e = pd.read_csv(path, index_col="opponent")
x = e.loc["sam"]
print(x) 
print(e.index)

#Path1 = Path(__file__).parent /"information.csv"
#r = pd.read_csv(Path1) # prediction :  FileNotFoundError




out_again = Path(__file__).parent /"out.csv"
d.to_csv(out_again)
a = pd.read_csv(out_again)
print(a.columns) 