n=int(input())
d={1000:'M',900:'XM',500:'D',400:'CD',100:'C',90:'XC',50:'L',40:'XL',10:'X',9:'IX',5:'V',4:'IV',1:'I'}
s=''
#while(n!=0):
for i in d.keys():
       h=n//i
       s=s+h*d[i]
       n=n%i
print(s)
