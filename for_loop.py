data=[1,2,3,4,5,6,7,8,9,10]
a=12
for i in data:
	for j in data:
		if i+j==a:
			print(i,j)

print("________")

b=[123,894,765]
for i in b:
	print(i)

print("________________")

a=[1,2,3,4]
b=[2,3,5,6]
c=[3,2,7,8]
for i in a:
	if i in b and i in c:
		print(i)
