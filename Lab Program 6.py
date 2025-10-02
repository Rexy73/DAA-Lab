import timeit
import random
import matplotlib.pyplot as plt
def Input(Array,n):
  for i in range(0,n):
    ele=random.randrange(1,99)
    Array.append(ele)

def partition(Array,low,high):
  i=(low-1)
  pivot=Array[high]
  for j in range(low,high):
    i=i+1;
    Array[i],Array[j]=Array[j],Array[i]
  Array[i+1],Array[high]=Array[high],Array[i+1]
  return(i+1)

def QuickSort(Array,low,high):
  if low<high:
    pi=partition(Array,low,high) 
    QuickSort(Array,pi+1,high)

N=[]
CPU=[]
trial=int(input("Enter the number of Trials:"))
for t in range(0,trial):
  Array=[]
  print("--->TRIAL NO:",t+1)
  n=int(input("Enter number of elements:"))
  Input(Array,n)
  start=timeit.default_timer()
  QuickSort(Array,0,n-1)
  times=timeit.default_timer()
  print("Sorted Array:")
  print(Array)
  N.append(n)
  CPU.append(round(float (times)*100000,2))
print("N CPU")
for t in range(0,trial):
  print(N[t],CPU[t])
plt.plot(N,CPU)
plt.scatter(N,CPU,color="red",marker="*",s=50)
plt.xlabel('Array size-N')
plt.ylabel('CPU Processing Time-CPU')
plt.title('Quick Sort Time Efficiency')
plt.show()
