def scale_amount(amount, people, base_people=4):
    return round(amount / base_people * people, 1)


def minutes_to_hours(minutes):
    return minutes // 60, minutes % 60


def is_enough(have, need):
    return have >= need


def cooking_level(minutes):
    if minutes <= 20:
        return "Quick"
    if minutes <= 60:
        return "Normal"
    return "Slow"


def show_dish(name):
    print("Today we cook:", name)


print(scale_amount(500, 4))
print(scale_amount(500, 10))
print(scale_amount(2, 6))
print(scale_amount(300, 3, 2))

h, m = minutes_to_hours(135)
print(h, m)

print(is_enough(750, 500))
print(is_enough(1.5, 2))

for time in [15, 45, 90]:
    print(time, cooking_level(time))

result = show_dish("Rice and beans")
print(result)

print(is_enough(1000, scale_amount(500, 10)))