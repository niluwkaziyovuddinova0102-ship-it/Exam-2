def merge_sort(list_1, list_2):
    merge = list_1 + list_2
    return sorted(merge)
print(merge_sort([1, 2, 3], [5, 4, 6]))  
print(merge_sort([8, 6, 4, 2], [-2, -6, 0, -4]))
print(merge_sort([120, 180, 200], [190, 175, 130]))