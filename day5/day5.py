# make a set of all values in the range 

# but it is redundant 

# let's try first 

f = open('day5/day5ip.txt')
ranges, ids = f.read().split('\n\n')

ranges = list(ranges.split())
ids = list(ids.split())

# print(ranges, ids)

# _------------------------------------------ SETS - TC - doesn't work 

# allnum = set()

# for r in ranges: 
#     min, max = map(int, r.split('-'))
#     # print(type(min), type(max))
#     for i in range(min, max+1):
#         allnum.add(i)

# print(allnum)

# count = 0

# for id in ids: 
#     if int(id) in allnum: 
#         count+=1

# print('count is ', count)

# -----------------------------------------------------------------
# okay sets don't work due to TC -> now let us store only min values as a hashmap ? 

# hashmap = {}
arr = []

for r in ranges: 
    min, max = map(int, r.split('-'))
    # print(type(min), type(max))
    # for i in range(min, max+1):
    arr.append((min,max))

# arr.sort()

# print(arr)
# arr.sort()
# print(arr)
# now find a number in hashmap such that the available id is greater than or equal to current and lesser than next element 

# we dont' need a hash map - we can use a tuple array too 

count = 0

for id in ids: 
    print('id in check', id)
    id = int(id)
    # brkidx = -1
    # find an id in ranges such that the next value is lesser than i 
    # for i in range(len(arr)): 
    #     print('arr', arr[i])
    #     if arr[i][0] > id: 
    #         # brkidx = i-1
    #         break
    #     # elif arr[i-1][1] >= id:
    #     #     count+=1
    #     #     break
    # brkidx = i-1
    # if brkidx > -1 and arr[brkidx][1] >= id: 
    #     print('updated count')
    #     count+=1
    for i in range(len(arr)):
        min,max = arr[i][0], arr[i][1]
        if min<=id<=max:
            count+=1
            break
    
# print(count)
    
    # find a number such that 
# print(hashmap.keys())
        # count+=1

print('count is ', count)


