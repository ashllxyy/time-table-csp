from itertools import product
import random

classes = ["Math", "Physics", "Chemistry", "Biology", "History", "English", "Art", "PE", "Computer", "Music"]
periods_per_class = {cls: random.randint(2,3) for cls in classes}

teachers = {cls: f"T{idx+1}" for idx, cls in enumerate(classes)}

rooms = [f"R{i+1}" for i in range(5)]

timeslots = [f"{8+i}AM" if i<4 else f"{i-4+1}PM" for i in range(8)]

variables = []
for cls, n_periods in periods_per_class.items():
    for i in range(n_periods):
        variables.append(f"{cls}_{i+1}")

domains = {var: list(product(timeslots, rooms)) for var in variables}

teacher_unavailable = {teacher: random.sample(timeslots, k=random.randint(0,2)) for teacher in teachers.values()}

def is_valid(assignment, var, value):
    t, r = value
    cls = var.split("_")[0]
    teacher = teachers[cls]

    if t in teacher_unavailable[teacher]:
        return False

    for other_var, other_val in assignment.items():
        ot, oroom = other_val
        ocls = other_var.split("_")[0]
        oteacher = teachers[ocls]

        if t == ot and r == oroom:
            return False

        if t == ot and teacher == oteacher:
            return False

    return True
