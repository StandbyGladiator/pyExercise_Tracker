from data import *
from models import *

exercises = {}   #List of exercises
workouts = []   #list of completed workouts

load_data(exercises)

def main_menu():
    print(f"\n\nSelect an option\n")
    print("1.   List Defined Exercises")
    print("2.   Add Exercise")
    print("3.   Add workout")
    print("4.   View Workouts")
    print("5.   Exit\n")

def add_workout():
    print("What exercise did you do?")
    i = 1
    exercise_list = exercises.keys()
    for exercise in exercise_list:
        print(f"{i}.   {exercise}")
        i += 1
    exercise_done =list(exercise_list)[int(input())-1]

    

    print(f"User completed {exercise_done}")


while(True):
    main_menu()
    selection = input("Selection: ")
    match int(selection):
        case 1:
            for exercise in exercises:
                print(exercise, exercises[exercise])
        case 2:
            pass
        case 3:
            add_workout()
        case 4:
            pass
        case 5:
            break
        case _:
            pass
            
