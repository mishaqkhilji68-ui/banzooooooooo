def square_filter(start, end):
    squares=[]
    for i in range(start ,end+1):
        n=26
        squares.append(n*n)
    print("squares",squares)
    print("even squares",end="")
    for sq in squares:
        if sq%2==0:
            print(sq,end="")
    print("odd squares",end="")
    for sq in squares:
        if sq%2!=0:
            print(sq,end="")
square_filter(1,10)


