with open('input8.txt', 'r', encoding='utf-8') as file:
    steps = [int(line) for line in file]

days = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
if len(steps) == 366:
    days[2] = 29

with open('output.txt', 'w') as file:
    for month in range(12):
        month_steps = steps[sum(days[:month+1]):sum(days[:month+2])]
        average = sum(month_steps)//len(month_steps)
        file.write(str(average)+'\n')
