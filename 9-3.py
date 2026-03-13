with open('input3.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()

first_chars = [line[0] for line in lines if line.strip()]

result = ''.join(first_chars)

with open('output.txt', 'w', encoding='utf-8') as f:
    f.write(result)
