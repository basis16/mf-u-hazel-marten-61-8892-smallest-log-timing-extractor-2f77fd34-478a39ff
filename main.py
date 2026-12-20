import glob,re
print(sum(map(int,re.findall(r'took=(\d{1,30})ms',open(f:=glob.glob('/input/*')[0]).read()))),file=open('/output/%s.out'%f[7:-3],'w'))