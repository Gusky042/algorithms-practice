def binary_search(items, target):
    
    low = 0
    high = len(items) - 1
    while low <= high:
        middle = (low + high) // 2
        if items[middle] == target:
            return middle
        if target > items[middle]:
            low = middle + 1
        else:
            high = middle - 1

    return None
