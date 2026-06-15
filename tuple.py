
cities = ("Vizag", "Guntur", "Vijayawada", "Kakinada", "Vizianagaram")
print("Tuple of cities:", cities)


def first_and_last(city_tuple):
    return (city_tuple[0], city_tuple[-1])

print("First and last cities:", first_and_last(cities))


students = (("John", 85), ("Alice", 92), ("Bob", 78), ("Charlie", 88), ("Diana", 95))
print("Tuple of students and grades:", students)


def sorted_student_names(student_tuple):
    names = [name for name, grade in student_tuple]
    return tuple(sorted(names))

print("Sorted student names:", sorted_student_names(students))


def unpack_three_elements(my_tuple):
    a, b, c = my_tuple
    print("First element:", a)
    print("Second element:", b)
    print("Third element:", c)


sample_tuple = ("Python", "FastAPI", "PostgreSQL")
unpack_three_elements(sample_tuple)
