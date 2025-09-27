def recurs_minmax(arr):
    if len(arr) == 1:
        return(arr[0],arr[0])
    elif len(arr) == 2:
        if arr[0] <= arr[1]:
            smallest = arr[0]
            largest = arr[1]
        else:
            smallest = arr[1]
            largest = arr[0]
        return (smallest, largest)
    
    elif len(arr) > 2:
        mid = len(arr) // 2
        left  = arr[:mid]
        right = arr[mid:]
        left_minmax  = recurs_minmax(left)
        right_minmax = recurs_minmax(right)

        if left_minmax[0] < right_minmax[0]:
            overall_min = left_minmax[0]
        else:
            overall_min = right_minmax[0]

        if left_minmax[1] > right_minmax[1]:
            overall_max = left_minmax[1]
        else:
            overall_max = right_minmax[1]

        return (overall_min, overall_max)


print(recurs_minmax([7]))                       # (7, 7)
print(recurs_minmax([9, 3]))                    # (3, 9)
print(recurs_minmax([1, 2, 4]))                 # (1, 4)
print(recurs_minmax([1, 2, 4, 5]))              # (1, 5)
print(recurs_minmax([77, -1, 2, 4, 5, 11, 22])) #(-1, 77)