import time
import matplotlib.pyplot as plt
def bs(arr,l,h,k):
    while l<=h:
        m=(l+h)//2
        if arr[m]==k:
            return m
        if arr[m]<k:
            l=m+1
        else:
            h=m-1
    return -1
def main():
    print("Program Name: Binary Search Algorithm")
    print("Programmer Name: Reyen Lourdes")
    values=[]
    times=[]
    r=int(input("\nEnter the number of run: "))
    for _ in range(r):
        n = int(input("Enter the number of elements: "))
        arr = sorted(list(map(int, input("\nEnter the elements of the array: ").split())))
        key = int(input("\nEnter the key element to be searched: "))
    
        repeat = 10000
        result = -1
        start = time.time()
        for _ in range(repeat):
            result = bs(arr,0, n-1, key)
        end = time.time()
        if result != -1:
            print(f"Key {key} found at position {result}")
        else:
            print(f"key {key} not found")
        tt=(end-start)*1000
        print(f"Time taken to search a key element = {tt} milliseconds \n")
        values.append(n)
        times.append(tt)
    plt.figure()
    plt.plot(values, times, 'o-')
    plt.xlabel('Number of elements (n)')
    plt.ylabel('Time taken (milliseconds)')
    plt.title('Binary Search Time Complexity')
    plt.grid(True)
    plt.show()
if __name__ == "__main__":
    main()
