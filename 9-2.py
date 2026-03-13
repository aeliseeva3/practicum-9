with open('input2.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()

result_lines = [line for line in lines if line.strip().lower().startswith('a')]

with open('output.txt', 'w', encoding='utf-8') as f:
    f.writelines(result_lines)
