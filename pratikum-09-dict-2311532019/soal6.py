schedule = {
    "Monday": ["Algorithms", "Calculus"],
    "Tuesday": ["English"],
    "Wednesday": ["Algorithms", "Physics", "Discrete Math"],
    "Thursday": ["Physics", "Calculus"],
    "Friday": ["Discrete Math"],
}

busiest_day_2019 = ""
max_courses_2019 = -1

for day, courses in schedule.items():
    if len(courses) > max_courses_2019:
        max_courses_2019 = len(courses)
        busiest_day_2019 = day

print(f"Busiest day: {busiest_day_2019} ({max_courses_2019} courses)")

target_course = input()
day_count_2019 = 0

for courses in schedule.values():
    if target_course in courses:
        day_count += 1

print(f"{target_course}: {day_count} days")