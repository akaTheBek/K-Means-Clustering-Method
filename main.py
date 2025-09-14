import random


data = [1,2,3,7,8,9,12,14,15]
cluster1 = list()
cluster2 = list()
cluster3 = list()
cluster_centers = random.choices(data, k=3)
print(cluster_centers)
print("****************")
for i in data:
    fark1 = abs(i - cluster_centers[0])
    fark2 = abs(i - cluster_centers[1])
    fark3 = abs(i - cluster_centers[2])

    if fark1 < fark2 and fark1 < fark3:
        cluster1.append(i)
    elif fark2 < fark3 and fark2 < fark1:
        cluster2.append(i)
    elif fark3 < fark1 and fark3 < fark2:
        cluster3.append(i)
print(cluster1)
print(cluster2)
print(cluster3)

