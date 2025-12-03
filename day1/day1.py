data = []
import math
with open('day1ip.txt', 'r') as file:
    data = list(file.read().split())

# print(data)

#now let us do what they gave
curr = 50 
res = 0 

for move in data:
    if curr==0:
        res+=1
        print("////////////////// value is 0 ////////////////////////////////////////////////////////////////////////////")
    side = move[0]
    count = int(move[1:])
    print('curr is', curr, 'side is', side, 'count is', count)
    while count>100:
        res+=1
        # this only takes care of higher ips.. but there are cases
        count-=100
    
    if side == 'R':
        if curr+count > 100 and curr!=0: 
            res+=1
            print('------------------ found 0 on the way -------------')
        curr = (curr+count)%100
        print('new curr', curr)
    else:
        if curr-count < 0 and curr!=0: 
            res+=1
            print('------------------ found 0 on the way -------------')
        curr = (curr-count)%100
        print('new curr', curr)


print(res)
