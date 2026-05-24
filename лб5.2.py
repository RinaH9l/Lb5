import secrets
from statistics import mean, median, stdev
from math import sqrt

values = [secrets.randbelow(100) + 1 for _ in range(100)]

avg_value = mean(values)                    # Среднее значение
mid_value = median(values)                  # Центральное значение
std_dev = stdev(values)                     # Дисперсия
sum_sqrt = round(sqrt(sum(values)), 2)      # Корень из суммы, округленный

print(f"Среднее = {avg_value}, Медиана = {mid_value}, Стд. отклонение = {std_dev}, Корень суммы = {sum_sqrt}")