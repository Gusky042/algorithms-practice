def count_all(dates):
    counts = {}                      # Start with an empty tally sheet
    for date in dates:               # Read each date
        if date in counts:           #     Already on the sheet?
            counts[date] += 1        #         add 1
        else:                        #     Otherwise,
            counts[date] = 1         #         write it with 1
    return counts                    # Return the sheet


def busiest_date(counts):
    
    busiest = None
    biggest = 0
    for date, count in counts.items():
        if count > biggest:
            biggest = count
            busiest = date
    return busiest
