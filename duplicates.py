def has_duplicate(dates):
    for i in range(len(dates)):          # take each date (by position i)
        for j in range(len(dates)):      #   compare with each date (by position j)
            if i != j and dates[i] == dates[j]:   # not itself, but same value
                return True              # found two the same
    return False                         # checked every pair, none the same

def has_duplicate_fast(dates):
    seen = set()                 # Start with an empty notepad
    for date in dates:           # Read each date, one by one
        if date in seen:         #     Already on the notepad?
            return True          #         duplicate found, stop
        seen.add(date)           #     Otherwise, write it down
    return False                 # Finished: no duplicates