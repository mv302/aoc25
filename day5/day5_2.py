f = open('day5/day5ip.txt')
ranges, ids = f.read().split('\n\n')

ranges = list(ranges.split())
ids = list(ids.split())

# ids are useless 

# okay now we have to find sort the ranges 

arr = []

for r in ranges: 
    min, mmax = map(int, r.split('-'))
    arr.append((min,mmax))

arr.sort()

#now let's merge elements if there is over lap 
i = 0
while i < len(arr)-1: 
    one = arr[i]
    two = arr[i+1]
    
    if one[1] >= two[0]: 
        # my previous is equal to greater than me 
        new = (one[0], max(one[1],two[1]))
        arr.pop(i)
        arr.pop(i)
        arr.insert(i, new)

        # arr.remove(one)
    else:
        i+=1

print(arr)

# now in this arr - count the no. of elements 
count = 0
for ele in arr: 
    count += ele[1] - ele[0] + 1
    # delete two and have only one 

print(count)