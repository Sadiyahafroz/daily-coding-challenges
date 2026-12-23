if __name__ == '__main__':
    x = int(input())
    y = int(input())
    z = int(input())
    n = int(input())
    l=[[i,j,k] for i in range(x+1) for j in range(y+1) for k in range(z+1)]
    # OR
    # for i in range(x+1):
    #     for j in range(y+1):
    #         for k in range(z+1):
    #             l.append([i,j,k])
    
    l2= [li for li in l if sum(li)!=n]
    print(l2)
                
