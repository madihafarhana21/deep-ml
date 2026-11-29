import math

PI = 3.14159

def power_grid_forecast(consumption_data):
    # 1) Subtract the daily fluctuation (10 * sin(2π * i / 10)) from each data point.
    # 2) Perform linear regression on the detrended data.
    # 3) Predict day 15's base consumption.
    # 4) Add the day 15 fluctuation back.
    # 5) Round, then add a 5% safety margin (rounded up).
    # 6) Return the final integer.

    days = list(range(1, 11))

    def fluct(i):
        return 10 * math.sin(2 * PI * i / 10)

    detrended = [y - fluct(d) for d, y in zip(days, consumption_data)]

    d_mean = sum(days) / len(days)
    y_mean = sum(detrended) / len(detrended)

    a = sum((d - d_mean) * (y - y_mean) for d, y in zip(days, detrended)) / sum((d - d_mean)**2 for d in days)
    b = y_mean - a * d_mean


    pred = a * 15 + b + fluct(15)

    return math.ceil(round(pred) * 1.05)
    pass