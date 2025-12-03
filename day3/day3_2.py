f = open('day3/day3ip.txt')
 
ip = list(f.read().split())

print(ip)

def find_max_idx(line, left, right):
    curr_max = 0
    bestidx = -1
    numarr = list(map(int, list(line)))
    for i in range(left, right): 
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


    # we have to append the maximum 12 times 

    # first time, we have to cover until 1 to n-11 digits
    n = 12
    length = len(line)
    leftidx = -1
    final_res = ''
    for i in range(n-1, -1, -1):
        biggest, leftidx = find_max_idx(line, leftidx+1,length-i)
        final_res += str(biggest)

    # now find the maximum in the rest 
    # restarr = list(map(int, list(line)))[its_idx+1:]
    # print(restarr)
    # biggest_second = max(restarr)
    # print(biggest_first, )

    # newnum = str(biggest_first)+str(biggest_second)
    print(final_res)
    s += int(final_res)

print(s)