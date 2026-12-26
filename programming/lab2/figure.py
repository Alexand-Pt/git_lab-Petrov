x = float(input())
y= float(input())



if x<0 and x>-6 and y<6 and y>0 and y<x+6 and (x**2 + y**2>4):
    print('in')
elif x>0 or x<-6 or y<0 or y>6 or((x**2 + y**2<4)) or y>x+6:
    print('out')
else:
    print('horizon')


if x>0 and x<6 and y<0 and y>-6 and(x**2 + y**2>4) and y>x-6:
    print('in')
elif x<0 or x>6 or y>0 or y <-6 or (x**2 + y**2<4) or y<x-6:
    print('out')
else:
    print('horizon')