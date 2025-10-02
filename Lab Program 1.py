import time
import matplotlib.pyplot as plt

def linear_search(arr, n, key):
    for i in range(n):
        if arr[i] == key:
            return i
    return -1


def linear_key(r):
    results = []
    for _ in range(r):
        n = int(input("Enter the number of elements: "))
        arr = list(map(int, input("\nEnter the elements of the array: ").split()))
        key = int(input("\nEnter the key element to be searched: "))

        repeat = 10000
        result = -1
        start = time.time()
        for _ in range(repeat):
            result = linear_search(arr, n, key)
        end = time.time()

        if result != -1:
            print(f"Key {key} found at position {result}")
        else:
            print(f"Key {key} not found")

        time_taken = (end - start) * 1000  # Convert to milliseconds
        print(f"Total Time taken = {time_taken} milliseconds\n")
        results.append((n, time_taken))

    return results


def plot_results(results):
    n_values = [result[0] for result in results]
    times = [result[1] for result in results]

    plt.figure()
    plt.plot(n_values, times, 'gD--')
    plt.xlabel('Number of elements (n)')
    plt.ylabel('Time taken (milliseconds)')
    plt.title('Linear Search Time Complexity')
    plt.grid(True)
    plt.show()


print("Program Name: Linear Search Algorithm")
print("Programmer Name: Reyen Lourdes")
r = int(input("Enter the number of inputs: "))
results = linear_key(r)
plot_results(results)
        
        
        
        
        
