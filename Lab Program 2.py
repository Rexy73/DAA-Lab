#Write a Program to solve Tower Of Hanoi problem and execute it for different number of disks
print("Program Name: Tower of Hanoi")
print("Programmer Name: Reyen Lourdes")
def TowerOfHanoi(n,source,destination,auxillary):
    if n==1:
        print("Move disk 1 from Source",source,"To Destination",destination)
        return
    TowerOfHanoi(n-1,source,auxillary,destination)
    print("Move Disk",n,"from source",source,"to destination",destination)

    TowerOfHanoi(n-1,auxillary,destination,source)


n=int(input("Enter number of Disks:"))
TowerOfHanoi(n,'S','D','A')
