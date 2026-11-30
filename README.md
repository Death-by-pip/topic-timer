# Topic Timer
A timer targeted towards instructors and educators that measures the time spent on individual topics.
Technically, it is a stopwatch, not a timer, but I only realized that after writing most of this README and it's a small enough detail that I don't think it worth it to fix now.

## The Problem
It can be difficult to gauge how the class struggles with different topics when so many can be covered in one class and if one has multiple classes. This program alleviates that by tracking various data to pinpoint how well classes receive different information.

## How It Works
![Diagram](diagram.png)

The program functions in a Python terminal. All user input is received through commands. This is designed to be a fast, easy-to-use system that, while it might take a second to pick up for users unfamiliar with terminals, will be rather capable in it's completely finished state.

## Tech stack
### Language: Python
### Libraries: csv, time, shutil
### External tools: none
### Data storage: The program functions in its own folder. The data is saved as csv files into the output folder when the `save` command is used. Any other files should be edited indirectly, through the program.

## Download
TODO: This section should also include at least one example of your project running  and some example input and output.
1. Download this git as a zip file.
2. Unzip the file into whatever folder you wish the program to be contained in.
3. create a folder titled "output" in this folder
4. Run `main.py` in this folder. You may need to [install Python](https://www.python.org/downloads/) if it does not work.

## Roadmap
### v1 - basic functionality
- [x] data.csv (columns: topic, duration, note)
- [x] variables: `running`, `timer_start_time`, `topic`, `command` (used to track the command being processed)
- [x] `start <topic>` (at this point, there is no list to confirm that `topic` is valid. `topic` is required, as there is no default value)
- [x] `stop [note]` - stops the timer and records an entry in data.csv. current time - `timer_start_time` into "time", `topic` into "topic", and `note` into "note"
- [x] `status` - returns the current time on the timer and the current topic
- [x] `help [command]`
- [x] `exit`
- [x] invalid input management / error handling
### v2 - basic data management
- [x] variables.txt - a plain text file to store certain variables between executions of the program. any variables that are saved here will henceforth be called persistent variables
- [x] `save <tag>` (at this point, `save` will *require* the `tag` parameter) - duplicates data.csv into output folder with the name "data (`tag`).csv"
- [ ] `save <tag>` - if a duplicate name is used, the program will ask the user for confirmation before rewriting the existing file
- [x] new persistent variables:  `term`
- [x] if `term` are not defined when the program is run, the program will ask the user for their values before beginning
- [x] `term [trm]` - gets or sets `term`
- [x] `reset`
- [x] add columns to data.csv: term
- [x] `stop [note]` records `term` into column "term"
### v3 - basic topic management
- [ ] topics.txt - a text file listing all topics in the order they will be covered
- [ ] new variables: `curr_topic`
- [ ] `top [top]` - gets or sets `curr_topic`
- [ ] `lsttop`
- [ ] `addtop <topic>` - cannot add a duplicate topic
- [ ] `rmvtop <topic>` - cannot remove `curr_topic` or a non-existent topic
- [ ] `clrtop` - will also set `curr_topic` to null
- [ ] `start [topic]` no longer requires `topic`. if it is not provided, it uses `curr_topic`
- [ ] `stop [note]` sets `curr_topic` to be the next topic in topics.txt after `curr_topic`
- [ ] `start [topic]` requires `topic` to be in topic.txt
### v4 - extra topic & timer functionality
- [ ] `pause`
- [ ] `unpause` - sets `timer_start_time`
- [ ] `skip` - switch to next topic in list
- [ ] `prev` - switch to the previous topic
- [ ] `addtop <topic> [index]` - now takes an optional parameter `index` for inserting a topic in the middle of the list
- [ ] `top` with no arguments now lists the next and previous topics in addition to the current one
### v5 - basic class management
- [ ] classes.txt - a text file listing all classes. e.g. if a professor teaches one class MWF at 2:30pm and another class TR at 3:30pm. This allows users to compare the different groups they are instructing.
- [ ] new variables: `curr_class`, `cls_day` (a single character from "MTWRF"), `cls_start_time`
- [ ] new columns in data.csv: class, day, start time
- [ ] `curr_class`, `cls_day`, and `cls_start_time` are set at the beginning of the program, as, unlike topics, they will not change every time the timer is stopped and begun. Thus, `start` and `stop` don't receive many changes.
- [ ] `stop` now records `curr_class` into "class", `cls_day` into "day", and `cls_start_time` into "time" when adding an entry to data.csv
- [ ] `cls [class]` - gets or sets `curr_class`
- [ ] `lstcls`
- [ ] `addcls <class> [index]` - cannot add a duplicate class
- [ ] `rmvcls <class>` - cannot remove a class that doesn't exist or is `curr_class`
- [ ] `clrcls` - will also set `curr_class` to null
### v6 - data recovery and failsafes
- [ ] new persistent variables: `paused_time`, `last_start_time`, `last_stop_time`, `topic`, `class`
- [ ] on program start, check if `paused_time` >0 or if `last_start_time` > `last_stop_time`. if true, this means the program was stopped before the timer was stopped last time the program was run. ask the user if they would like to restore the lost timer. if they would, initiate variables according to the persistent variables. if they would not, or if there is no lost data, reset the persistent variables excluding `subject` and `term`, and initiate variables as usual
- [ ] `unpause`, `start` now update `last_start_time`
- [ ] `pause`, `stop` now update `last_stop_time`
### v7 - multiple subjects
- [ ] data.csv removed
- [ ] topics.txt removed
- [ ] classes.txt removed
- [ ] new persistent variables: `subject`
- [ ] when the program is run for the first time, it asks the user to define `subject`, it will create corresponding `subject`.csv, `subject`.topics, and `subject`.classes files. everything that would have accessed data.csv, topics.txt, or classes.txt will now access the equivalent file corresponding to the current value of `subject` (the .topics and .classes files are plain text, but have the names for disambiguation and to discourage users from editing them directly)
- [ ] `subject [sbj]` - gets or sets `subject`
- [ ] setting `subject` to a value that does not already have corresponding .csv, .topics, and .classes files will cause the program to ask the user if they would like it to create a new subject. if so, it will create the .csv, .topics, and .classes files
- [ ] `save <tag>` - the saved csv files are now named "`subject` (`tag`).csv"
### v8 - polish
- [ ] new persistent variables: `next_tag`
- [ ] `undo`
- [ ] `last`
- [ ] `save [tag]` no longer requires a tag. if it is not supplied by the user, the program will use `next_tag` as the tag and increment `next_tag`
- [ ] alternatively, `next_tag` is not added and the default tag is the date and time the file was saved
- [ ] make commands that make major permanent changes, such as `reset` require confirmation

## Demo
[Video Demo](https://youtu.be/rZbmaNCkG4g)