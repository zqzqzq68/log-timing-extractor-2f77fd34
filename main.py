from re import*
from glob import*
f=glob('/input/*')[0]
print(sum(map(int,findall('took=(\d+)ms',open(f).read()))),file=open('/output/'+f[7:-3]+'.out','w'))
