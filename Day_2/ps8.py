a=float(input())
b=float(input())
n=int(input("Type a number :"))
match n:
    case 1:
        print('Absolute value A:', abs(int(a)))
        print('Absolute value B:', abs(int(b)))
    case 2:
        print('Round value A:', round(a))
        print('Round value B:', round(b))
    case 3:
        print('Square value A:', pow(int(a),2))
        print('Square value B:', pow(int(b),2))
    case 4:
        print('Divide value A/B:', divmod((a),(b)))
        
    case 5:
        print('Maximum value A , B:', max(int(a),int(b)))
        print('Minimum value A , B:', min(int(a),int(b)))
    case 6:
        print('Sum value A B:', sum([int(a),int(b)]))
       
    
