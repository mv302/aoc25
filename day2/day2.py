with open('day2/day2ip.txt', 'r') as file:
    data = list(file.read().split(','))

# print(data)
overall = 0 
overallsum = 0
for i in range(len(data)): 
    a,b = data[i].split('-')
    data[i] = (a,b)


    # now a is start b is end 

    # move a to nearest highest even digits 
    # move b to nearest lowest even digits 
    # print(a)
    if len(a)%2==1: 
        a = '1' + '0'*len(a)
    if len(b)%2==1: 
        # print('original b is', b)
        b = '9'*(len(b)-1)
    # now we have only even number of digits 

    # we can do brute force by splitting left and right and comapre from a to b
    # but then let's see if we can find a pattern 

    if int(a)<int(b):
        print('a, b is', a,b) 
        count = 0
        s = 0
        # print(a)
        left_a, right_a = int(a[:len(a)//2]), int(a[len(a)//2:])
        # print(left_a, right_a)
        left_b, right_b = int(b[:len(b)//2]), int(b[len(b)//2:])



    
    # add all other inbetweens # e.g. from 23 to 5050 means.. add all from 3 to 49
    # so do n*(n+1)/2 
        if left_a==left_b: 
            # check if left_a is in between right_a and right_b
            if right_a<=left_a<=right_b: 
                count+=1 
                s += int(str(left_a)*2)
        else: 
            if int(a)<=int(str(left_a)*2)<=int(b): 
                count+=1

                # new_num = str(left_a)+str(left_b)
                s += int(str(left_a)*2)
                print('added number is a', int(str(left_a)*2))
            # print('str multiply', str(left_b)*2)
            if int(a)<=int(str(left_b)*2)<=int(b): 
                count+=1
                # new_num = str(left_b)+str(left_b)
                s += int(str(left_b)*2)
                print('added number is b', int(str(left_b)*2))

            count += left_b*(left_b+1)//2  # sum from 1 upto 50
            count -= left_a*(left_a-1)//2 # reduce sum from 1 to 2 

            for i in range(left_a+1, left_b): # not including 23 and 50 
                newnum = str(i)+str(i)
                s += int(newnum)
                print('new num is ', newnum)

        overall += count
        count = 0
        overallsum += s
        s = 0
    elif int(a)==int(b): 
        # for cases like 5555 5555 
        if  int(a[:len(a)//2]) == int(a[len(a)//2:]):
            overallsum += int(a)
    print('overall sum is', overallsum)
print(overallsum)

