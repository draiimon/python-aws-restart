import os
import subprocess

# Exercise 1: Using os.system
os.system("ls")

# Exercise 2: Using subprocess.run
subprocess.run(["ls"])

# Exercise 3: Using subprocess.run with two arguments
subprocess.run(["ls","-l"])

# Exercise 4: Using subprocess.run with three arguments
subprocess.run(["ls","-l","README.md"])

# Exercise 5: Retrieving system information
command="uname"
commandArgument="-a"
print(f'Gathering system information with command: {command} {commandArgument}')
subprocess.run([command,commandArgument])

# Exercise 6: The lab text labels this disk-space information, but its supplied command is ps -x.
command="ps"
commandArgument="-x"
print(f'Gathering active process information with command: {command} {commandArgument}')
subprocess.run([command,commandArgument])
