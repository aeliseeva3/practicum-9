with open('input10.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()

current_date = lines[0].strip()
current_day, current_month = map(int, current_date.split('.'))

n = int(lines[1].strip())

result = []

def date_to_days(day, month):
    days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    return sum(days_in_month[:month-1]) + day

current_days = date_to_days(current_day, current_month)

for i in range(2, 2 + n):
    parts = lines[i].strip().split()
    cell_number = int(parts[0])
    storage_date = parts[1]
    
    storage_day, storage_month = map(int, storage_date.split('.'))
    storage_days = date_to_days(storage_day, storage_month)
    
    days_diff = current_days - storage_days
    
    if days_diff > 3:
        result.append(str(cell_number))

with open('output.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(result))
