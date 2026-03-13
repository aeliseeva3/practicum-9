with open('input6.txt', 'r', encoding='utf-8') as file:
    lines = file.readlines()

try:
    n = int(lines[0].strip())
except (ValueError, IndexError):
    with open('output.txt', 'w') as file:
        file.write("ERROR")
else:
    if len([line for line in lines[1:] if line.strip()]) == n:
        with open('output.txt', 'w') as file:
            file.write("YES")
    else:
        with open('output.txt', 'w') as file:
            file.write("NO")

