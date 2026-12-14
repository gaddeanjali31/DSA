s=input()
j=len(s)-1
i,f=0,0
while(i<j):
    if(s[i]==s[j]):
        i+=1
        j-=1
    else:
        f=1
        break
if f==0:
    print("Palindrome")
else:
    print("Not an Palindrome")
