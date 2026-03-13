with open('input4.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()

long_lines = [line for line in lines if len(line.rstrip('\n')) > 20]

with open('output.txt', 'w', encoding='utf-8') as f:
    f.writelines(long_lines)
