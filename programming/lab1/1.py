x = float(input())
y = float(input())

if 0<x<2 and 1<y<2 and (x**2 + (y-1)**2 >1):
    print('in M1')
elif x<0 or x>2 or y<1 or y>2 or (x**2 + (y-1)**2 <1):
    print('out')
else:
    print('horizon')

if -2<x<-0.5 and 0<y<1 and ((x+1)**2 + y**2 <1) and (x**2 + (y-1)**2 >1) and (x**2 + y**2 >1):
    print('in M2')
elif x<-2 or x>-0.5 or y<0 or y>1 or ((x+1)**2 + y**2 >11) or (x**2 + (y-1)**2 <1) or (x**2 + y**2 <1):
    print('out')
else:
    print('horizon')

if 0<x<0.9 and 0<y<0.9 and (x**2 + y**2 <1) and (x**2 + (y-1)**2 <1) and ((x-1)**2 + y**2 <1):
    print('in M3')
elif x<0 or x>0.9 or y<0 or y>0.9 or (x**2 + y**2 >1) or (x**2 + (y-1)**2 >1) or ((x-1)**2 + y**2 >1):
    print('out')
else:
    print('horizon')

if 0.4<x<1 and -1<y<0 and (x**2 + y**2 >1) and ((x-1)**2 + y**2 <1):
    print('in M4')
elif x<0.4 or x>1 or y<-1 or y>0 or (x**2 + y**2 <1) or ((x-1)**2 + y**2 >1):
    print('out')
else:
    print('horizon')

if -2<x<0 and -2<y<0 and ((x+1)**2 + y**2 >1) and (x**2 + (y+1)**2 >1):
    print('in M5')
elif x<-2 or x>0 or y<-2 or y>0 or ((x+1)**2 + y**2 <1) or (x**2 + (y+1)**2 <1):
    print('out')
else:
    print('horizon')