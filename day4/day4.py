f = open('day4/samplecase.txt')
ip = list(f.read().split())

for i in range(len(ip)): 
    ip[i] = list(ip[i])

# print(ip)

def check_window(a, b, maxi, maxj, ip):
    counter = 0
    print('a is ', a, 'b is ', b)
    for i in range(a-1, a+2): 
        for j in range(b-1, b+2): 
            print(i,j)
            if i==a and j==b: 
                continue
            if i >= 0 and j>=0 and j<maxj and i<maxi and ip[i][j]=='@': 
                counter+=1
    if counter<4:
        return True
    else:
        return False
            
# ok lets do this in a generic way - by having a 3x3 window and moving through it 
# if the corners doesn't exist - I will ignore it 
# if i,j = a,b then i dont do it 
maxi = len(ip)
maxj = len(ip[0])
valid = 0 

# flag = True 
while True: 
    count = 0
    for a in range(maxi): 
        for b in range(maxj): 

            # check the window 
            if ip[a][b]=='@':
                if (check_window(a,b, maxi, maxj, ip)):
                    ip[a][b] = '.'
                    count+=1 
    
    if count==0: 
        break
    else:
        valid+=count


print(valid)