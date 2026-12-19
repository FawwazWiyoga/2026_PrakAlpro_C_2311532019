schedule_2019 = {
    "Monday": ["Algorithms", "Calculus"],
    "Tuesday": ["English"],
    "Wednesday": ["Algorithms", "Physics", "Discrete Math"],
    "Thursday": ["Physics", "Calculus"],
    "Friday": ["Discrete Math"],
}

busiest_day_2019 = ""
max_courses_2019 = -1

for day_2019, courses_2019 in schedule_2019.items():
    if len(courses_2019) > max_courses_2019:
        max_courses_2019 = len(courses_2019)
        busiest_day_2019 = day_2019

print(f"Busiest day: {busiest_day_2019} ({max_courses_2019} courses)")

target_course_2019 = input()
day_count_2019 = 0

for courses_2019 in schedule_2019.values():
    if target_course_2019 in courses_2019:
        day_count_2019 += 1

print(f"{target_course_2019}: {day_count_2019} days")