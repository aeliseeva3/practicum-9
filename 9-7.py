with open('input7.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()

with open('input7.txt', 'w') as file:
    file.writelines([line for line in lines if line.strip() != "100"])
