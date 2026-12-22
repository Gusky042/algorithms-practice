def count_date(dates, date_asked):
    counter = 0
    for date in dates:
        if date == date_asked:
            counter += 1
    return counter

