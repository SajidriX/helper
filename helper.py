#!/usr/bin/python3

import sys
import subprocess
from difflib import SequenceMatcher as sqm

#funcs

def get_k_sim(a,b) -> float:
    return sqm(None,a,b).ratio() #returns the similarity coefficient of two strings


if len(sys.argv) < 2:
    sys.exit(0)

#getting command
bad_command = sys.argv[1]
print("Oops! Bad command! Who doesn't have it?")

#getting dnf list
try:
    result = subprocess.run(
        ['dnf', '-C', 'search', bad_command, '--quiet'],
        capture_output=True,
        text=True,
        timeout=30
    )
    #got list
    lines = result.stdout.splitlines()
except Exception as e:
    print(f"Error: {e}")
    sys.exit(0)

#parsing
packages = []
for line in lines:
    line = line.strip()

    if not line or ':' not in line:
        continue
    #skips all additional data
    if any(line.lower().startswith(phrase) for phrase in ('совпадающие поля', 'matching fields', 'last metadata')):
        continue
    pkg_full = line.split(':', 1)[0].strip()
    if pkg_full:
        pkg_name = pkg_full.split('.')[0]
        packages.append(pkg_name)

if not packages:
    print("No matching packages found.")
    sys.exit(0)

#removing duplicates
unique = []
for pkg in packages:
    if pkg not in unique:
        unique.append(pkg)

#sorting
scored = []
for pkg in unique:
    k = get_k_sim(bad_command,pkg)
    scored.append((pkg,k))#adding pairs

scored.sort(key = lambda x: x[1], reverse=True)

#output
print(f"Found {len(unique)} packages")

#>10 packages
if len(scored) >= 10:
    for i in range(10):
        print(scored[i][0])

    print(f"... and {len(scored)-10} packages")

    want = input("Wanna see more? [y/N] ")

    #printing other packages
    if want.lower() == 'y':
        for j in range(10, len(scored)):   
            print(scored[j][0])

#<10 packages
else:
    for i in range(len(scored)):
        print(scored[i][0])

print("Goodbye! I wish you to never make mistakes in commands again!")