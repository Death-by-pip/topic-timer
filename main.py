import time
import csv
import shutil

def append_data(topic, duration, term, note):
    with open('data.csv', mode='a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow([topic, duration, term, note])

persistent_variables = {
    "term": 0
}

def set_var(variable, value):
    index = persistent_variables[variable]

    with open("variables.txt", "r", encoding="utf-8") as file:
        lines = file.readlines()
    lines[index] = value
    with open("variables.txt", "w", encoding="utf-8") as file:
        file.writelines(lines)

def get_var(variable):
    with open("variables.txt", "r", encoding="utf-8") as file:
        lines = file.readlines()
        return lines[persistent_variables[variable]].strip()

help_txt = """start <topic> - starts the timer and sets the current topic

stop [note] - stops the timer and records an entry in data

status - prints the current time of the timer

help - lists or describes commands

exit - ends the program

reset - wipes all entries

save <tag> - saves data to the output folder

term [trm] - sets or gets term"""

help_dict = {
    "start": """start <topic>
if the timer is not running, starts the timer and sets the current topic""",
    "stop": """stop [note]
if the timer is running, stops the timer, then records the topic, duration, term, and note (if provided) in data.csv""",
    "status": """status
if the timer is running, prints time since the timer was started""",
    "exit": """exit
terminates the program""",
    "help": """help [command]
lists all commands or describes the specified command in more detail""",
    "reset": """reset
resets data.csv to its empty state, with only the column labels""",
    "save": """save <tag>
makes a copy of data.csv in data.csv, marked with the provided tag""",
    "term": """term [trm]
if trm is provided, term is set to trm. otherwise, term is printed""",
}

running = False
timer_start_time = 0
topic = ""

while get_var("term")=="":
    set_var("term", input("Please label the current instructional term:\n"))
# the program would technically work without term being defined, but the desired output is for it to be defined

while True:
    # the command is stripped just to ensure that leading & trailing whitespace won't be parsed as part of the command. for example, preventing term from being set to an empty value
    command = input("\n>>> ").strip().split(" ")
    
    if len(command) < 1:
        print("You must input a command.")
    elif command[0] == "help":
        if len(command) == 1:
            print(help_txt)
        # I don't check any command parts after the second so that if the user writes something like "help start <topic>" it'll still work
        elif command[1] in help_dict:
            print(help_dict[command[1]])
        else:
            print("I don't know that command!")
    elif command[0] == "start":
        if len(command) < 2:
            print("missing field: <topic>")
        elif not running:
            topic = " ".join(command[1:])
            if "," in topic:
                print("Topic cannot contain commas")
            else:
                timer_start_time = time.time()
                running = True
        else:
            print("Timer is already running!")
    elif command[0] == "stop":
        if running:
            time_elapsed = time.time() - timer_start_time
            note = ""
            if len(command) > 1:
                note = " ".join(command[1:])
            if "," in note:
                print("Note cannot contain commas")
            else:
                append_data(topic, time_elapsed, get_var("term"), note)
                running = False
                print("Data logged. Time: " + str(time_elapsed))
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
            filename = "output/data (" + " ".join(command[1:]) + ").csv"
            shutil.copy("data.csv", filename)
            print("Data Copied")
    elif command[0] == "term":
        if len(command) < 2:
            print(get_var("term"))
        elif "," in " ".join(command[1:]):
            print("Term cannot contain commas")
        else:
            set_var("term", " ".join(command[1:]))
            print("Successfully set")
    elif command[0] == "exit":
        break
    elif command[0] == "reset":
        with open('data.csv', mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(["topic", "duration", "term", "note"])
        print("All entries have been cleared")
    else:
        print("I don't know that command!")