p=float(input("enter the principal amount\n"))
t=float(input("enter the time\n"))
r=float(input("enter the rate\n"))
ci=p*(1+r/100)**t-p
print("compound interest is",ci)   