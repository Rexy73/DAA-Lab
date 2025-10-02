def factorial(n):
    fact=1
    for i in range(1,n+1):
        fact=fact*i
    return fact

def binomialCoeff_brutoforce(n, k):
    return factorial(n)//(factorial(k)*factorial(n-k))

def binomialCoeff_DP(n, k):
    c = [[0 for j in range(k+1)] for i in range(n+1)]
    for i in range(n+1):
       for j in range(min(i,k)+1):
            if j==0 or j==i:
                c[i][j]=1
            else:
                c[i][j]=c[i-1][j-1]+c[i-1][j]
    return c[n][k]
n=int(input("Enter the values of n:"))
k=int(input("Enter the values of k:"))
result_brutoforce=binomialCoeff_brutoforce(n, k)
result_DP=binomialCoeff_DP(n, k)
print(f"Binomial Coefficient(Brute Force):{result_brutoforce}")
print(f"Binomial Coefficient(Dynamic Programming):{result_DP}")
