import sympy
from sympy import *

#Taylor series for e^x
x,t,s,p,a,y = symbols("x,t,s,p,a,y")
function_e = exp(x) 
n = 15 
x0 = 0 
result_e = function_e.subs(x,x0) #subbing n=0 into the taylor series
for i in range(1,n):
    result_e += diff(function_e,x,i).subs(x,x0)*(x-x0)**(i)/factorial(i) #the remaining taylor series
pretty_print(result_e)

print()
print()

#Taylor series for sin(t)
function_sin = sin(t)
n = 20
t0 = 0
result_si = function_sin.subs(t,t0)
for z in range(1,n):
    result_si += diff(function_sin,t,z).subs(t,t0)*(t-t0)**(z)/factorial(z)
pretty_print(result_si)

print()
print()

#Taylor series for cos(s)
function_cos = cos(s)
n = 20
s0 = 0
result_co = function_cos.subs(s,s0)
for q in range(1,n):
    result_co +=diff(function_cos,s,q).subs(s,s0)*(s-s0)**(q)/factorial(q)
pretty_print(result_co)

print()
print()

#Taylor series for ln(1+p)
function_ln = log(1+p)
n = 20
p0 = 0
result_ln = function_ln.subs(p,p0)
for q in range(1,n):
    result_ln +=diff(function_ln,p,q).subs(p,p0)*(p-p0)**(q)/factorial(q)
pretty_print(result_ln)

print()
print()

#Taylor series for 1/1-x
function_over = (1-a)**(-1)
n = 20
a0 = 0 
result_1 = function_over.subs(a,a0)
for q in range(1,n):
    result_1 +=diff(function_over,a,q).subs(a,a0)*(a-a0)**(q)/factorial(q)
pretty_print(result_1)

print()
print()

#Taylor series for tan inverse(y)
function_tan = atan(y)
n = 20
y0 = 0
result_tan = function_tan.subs(y,y0)
for q in range(1,n):
    result_tan +=diff(function_tan,y,q).subs(y,y0)*(y-y0)**(q)/factorial(q)
pretty_print(result_tan)