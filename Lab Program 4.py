def power_bruteforce(a,n):
    result=1
    for i in range(n):
        result*=a
    return result
def power_divide_conquer(a,n):
    if n==0:
        return 1
    elif n%2==0:
        return power_divide_conquer(a*a,n//2)
    else:
        return a*power_divide_conquer(a*a,n//2)
print('Program name : Brute Force & Divide&Conquer Algorithm')
print('Programmer Name : Reyen Lourdes')
a,n=map(int,input("Enter the Value of 'a' and 'n' :").split())

result_brute_force=power_bruteforce(a,n)
result_divide_conquer=power_divide_conquer(a,n)

print("Result using Brute Force Algorithm:",result_brute_force)
print("Result using Divide and Conquer Algorithm:",result_divide_conquer)
