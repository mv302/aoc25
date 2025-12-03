import re 

pattern = r"^(\d+)\1+$"
# pattern = "[ab]"

with open('day2/day2ip.txt', 'r') as file:
    data = list(file.read().split(','))

s = 0 

for i in range(len(data)): 
    a,b = data[i].split('-')
    
    for i in range(int(a), int(b)+1):
        if re.match(pattern, str(i)): 
            s+=i
            print(i)

print(s)

