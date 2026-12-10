#take input three sides of cuboid and a number i.e x,y,z,n 
#print all possible permutations in this format [x,y,z] such that x+y+z != n 

x = int(input())
y = int(input())
z = int(input())
n = int(input())

per = [[i,j,k] for i in range(x+1) for j in range(y+1) for k in range(z+1) if i+j+k != n]
print(per)


