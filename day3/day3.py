f = open('day3/day3ip.txt')
 
ip = list(f.read().split())

print(ip)

def find_max_custom(line):
    curr_max = 0
    bestidx = -1
    numarr = list(map(int, list(line)))[:len(line)-1]
    for i in range(len(numarr)): 
        if numarr[i]>curr_max: 
            curr_max = numarr[i]
            bestidx = i
    # print(curr_max, bestidx)
    return curr_max, bestidx

# find the maximum 2 digit subsequence in each line 

# find the maximum number from 1 to n-1 (leaving last digit alone)

# now pick the maximum number from this index to the right of it 
s = 0
for line in ip: 
    #find the max number from 1 to n-1
    # line is a str
    print('ip is', line)
    biggest_first, its_idx = find_max_custom(line)

    # now find the maximum in the rest 

    restarr = list(map(int, list(line)))[its_idx+1:]
    # print(restarr)
    biggest_second = max(restarr)
    print(biggest_first, )

    newnum = str(biggest_first)+str(biggest_second)
    s += int(newnum)

print(s)