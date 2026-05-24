import random
from datetime import datetime, timedelta
from array import array

def rand_date(num_dates, years_back):
    today = datetime.now()
    start_date = today - timedelta(days=365 * years_back)
    dates_array = array('i')
    for _ in range(num_dates):
        random_days = random.randint(0, 365 * years_back)
        random_date = start_date + timedelta(days=random_days)
        dates_array.append(int(random_date.timestamp()))
    return dates_array

def calc(dates_array):
    differences = []
    date_objects = [datetime.fromtimestamp(ts) for ts in dates_array]
    for i in range(1, len(date_objects)):
        delta = date_objects[i] - date_objects[i - 1]
        differences.append(abs(delta.days))
    return differences, date_objects

def main():
    dates = rand_date(10, 5)
    differences, date_objects = calc(dates)
    date_strings = [date.strftime('%Y-%m-%d') for date in date_objects]
    print("\nРазница в днях между соседними датами:")
    for i in range(len(differences)):
        date1 = date_strings[i]
        date2 = date_strings[i + 1]
        print(f"Между {date1} и {date2}: {differences[i]} дней")

main()