with open('input9.txt', 'r') as file:
    lines = [line for line in file]

import os
os.makedirs('simple', exist_ok = True)

with open ('simple/output.txt', 'w') as file:
    for index in range(1, len(lines), 2):
        file.write(lines[index])
