def selection_sort(items):
    items = list(items)                                         # work on a copy
    for i in range(len(items)):                                 # each position to fill
        smallest = i                                            # assume the smallest is here
        for j in range(i + 1, len(items)):                      # every position after i
            if items[j] < items[smallest]:                             # smaller than the smallest so far?
                smallest = j                                   # remember that position
        items[i], items[smallest] = items[smallest], items[i]   # swap
    return items



