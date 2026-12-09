# Running simple Linux commands from Python

import os
import subprocess

print("Using os.system:")
os.system("pwd")

print("Using subprocess.run:")
subprocess.run(["ls", "-l"])
