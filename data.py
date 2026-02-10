#Functions to read and load the data

def load_data(exercises):
    try:
        with open("./data/exercises.csv") as file:
            for line in file:
                input = line.split(",")
                exercises[input[0]] = input[1]
               
    except:
        print("Disaster")
    




def save_data():
    pass
