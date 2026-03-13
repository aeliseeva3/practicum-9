try:
    with open('input5.txt', 'r', encoding='utf-8') as f:
        a, b, c = map(int, f.read().split())
   
    result = a / b + c
    
    with open('output.txt', 'w') as f:
        f.write(str(result))
        
except ZeroDivisionError:
    with open('output.txt', 'w') as f:
        f.write("division by 0")
except ValueError:
    with open('output.txt', 'w') as f:
        f.write("data error")


