if __name__ == '__main__':
    l =[]
    num=set()
    std=[]
    for _ in range(int(input())):
        name = input()
        score = float(input())
        l.append([name,score])
        num.add(score)
    num=sorted(num) # sorted always list, even if the input is set, and sort() does not work on sets
    #print(type(num))
    number= num[1]
    for name,score in l:
        if score== number:
            std.append(name)
        
    print(*sorted(std), sep='\n')
