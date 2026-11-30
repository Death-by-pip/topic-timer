import time
import csv
import shutil

def append_data(topic, duration, note):
    with open('data.csv', mode='a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow([topic, duration, note])

persistent_variables = {
    "term": 0
}

def set_var(variable, value):
    index = persistent_variables[variable]

    with open("example.txt", "r", encoding="utf-8") as file:
        lines = file.readlines()
    lines[index] = value
    with open("example.txt", "w", encoding="utf-8") as file:
        file.writelines(lines)

def get_var(variable):
    with open("example.txt", "r", encoding="utf-8") as file:
        lines = file.readlines()
        return lines[persistent_variables[variable]].strip()

help_txt = """start <topic> - starts the timer and sets the current topic

stop [note] - stops the timer and records an entry in data

status - prints the current time of the timer

help - lists or describes commands

exit - ends the program"""

help_dict = {
    "start": """start <topic>
if the timer is not running, starts the timer and sets the current topic""",
    "stop": """stop [note]
if the timer is running, stops the timer, then records the topic, duration, and note (if provided) in data.csv""",
    "status": """status
if the timer is running, prints time since the timer was started""",
    "exit": """exit
terminates the program""",
    "help": """help [command]
lists all commands or describes the specified command in more detail"""
}

running = False
timer_start_time = 0
topic = ""

while get_var("term")=="":
    set_var("term", input("Please label the current instructional term:\n"))

while True:
    command = input("\n>>> ").split(" ")
    
    if len(command) < 1:
        print("You must input a command.")
    elif command[0] == "help":
        if len(command) == 1:
            print(help_txt)
        elif command[1] in help_dict:
            print(help_dict[command[1]])
        else:
            print("I don't know that command!")
    elif command[0] == "start":
        if len(command) < 2:
            print("missing field: <topic>")
        elif not running:
            timer_start_time = time.time()
            topic = " ".join(command[1:])
            running = True
        else:
            print("Timer is already running!")
    elif command[0] == "stop":
        if running:
            if len(command) == 1:
                append_data(topic, time.time() - timer_start_time, "")
            else:
                append_data(topic, time.time() - timer_start_time, " ".join(command[1:]))
            running = False
            print("Data logged. Time: " + str(time.time() - timer_start_time))
        else:
            print("Timer isn't running!")
    elif command[0] == "status":
        if running:
            print(str(time.time() - timer_start_time))
        else:
            print("Timer isn't running!")
    elif command[0] == "save":
        if len(command) < 2:
            print("missing field: <topic>")
        else:
            shutil.copy("data.csv", "ouput/data (" + " ".join(command[1:]) + ").csv")
            print("Data Copied")
    elif command[0] == "exit":
        break
    else:
        print("I don't know that command!")