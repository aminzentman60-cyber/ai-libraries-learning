import numpy as np

data_number_of_matchs = np.array([[75,82,68,90,85],
                                  [12,9,15,7,10],
                                  [65,70,58,78,72]
])

x = np.mean(data_number_of_matchs, axis=1)
y = np.max(data_number_of_matchs[0])  
z = np.min(data_number_of_matchs[0])
k  = np.max(data_number_of_matchs[1])

atleast = data_number_of_matchs[0][(data_number_of_matchs[0] >= 80)&
                                   (data_number_of_matchs[1] <= 10)&
                                   (data_number_of_matchs[2] >= 70)]



rotbe = np.argsort(data_number_of_matchs[0])[::-1]
error_best = data_number_of_matchs[1][rotbe]
best_3 = error_best[0:3]
sum_best_3 = np.sum(best_3)




b = 0
mean_score = np.mean(data_number_of_matchs[0])
for i in data_number_of_matchs[0]:
    if i > mean_score:
        b += 1



e = data_number_of_matchs[1:3,(data_number_of_matchs[1] > 10) & (data_number_of_matchs[2] < 65)]

print(e)













#scores = np.array([75,82,68,90,85])

#inforcer_errors = np.array ([12,9,15,7,10])

#serve_success = np.array([65,70,58,78,72])
#data_number_of_matchs = stack(scores, inforcer_errors, serve_success)