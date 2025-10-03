def common_elements(royxat1, royxat2):
    natija = []
    for son in royxat1:
        if son in royxat2 and son not in natija:
           natija.append(son)
    return natija
print(common_elements([-1, 3, 4, 6, 7, 9], [1, 3]))
print(common_elements([1, 3, 4, 6, 7, 9], [1, 2, 3, 4, 7, 10]))
print(common_elements([1, 2, 2, 2, 3, 4, 5], [1, 2, 4, 5]))
print(common_elements([1, 2, 3, 4, 5], [10, 12, 13, 15]))