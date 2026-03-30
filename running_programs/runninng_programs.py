"""Using subprocess allows us to run terminal commands using python.
This code only works in a Windows Operating System.

Reason:
    'tasklist' is a command prompt/windows terminal command that allows
    interaction with processes.

    Using subprocess, we call the `chech_output()` function which checks
    the output for our command (in this case, tasklist).

    The result is given as raw bytes data so we decode it with,`decode("utf-8")`
    then finally print out the tasks.
"""

import subprocess

tasks = subprocess.check_output(['tasklist']).decode("utf-8")


# Function to find is a task is running or not
def task_is_running(taskname):
    if taskname.lower() in tasks.lower():
        print(f"`{taskname}` is running!")
    else:
        print(f"`{taskname}` not found!")


print("========================",
      "CURRENTLY RUNNING PROGRAMS",
      "========================\n",
      tasks)

task_is_running("python")