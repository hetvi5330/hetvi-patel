s = 'ACTM training for BCA'
print(s[5:13])
print(s[-13:-6])
print([s.title()])
print(s.split())
print(s.lower())
print(s.upper())
print(s.replace('a','A'))
sss=s.split()
new='**  '.join(sss)
print(new)
ss=s.replace('A','@')
li=[True,1,2,3,'hetvi','kisu']
print(li[2:5])
li.extend(['david','Eve'])
a=li.pop()
print(li,a)
print(li.index('kisu'))
print(li[2])
t = (8,3,5,1,2)
sorted_tuple = tuple(sorted(t))
print(sorted_tuple)
Employee = {"Name" : "Jhon","Age" : 19,"salary" : 26000}
print(Employee.keys())
Employee.update({"Age":33})
print(Employee.items())
print(Employee)
s1={1,5,'bb'}
s2={3,5,'cc'}
s3=s1.union(s2)
print(s3)
s4=s1.intersection(s2)
s3.update({10,'dd'})
print(s3)

a=int(input("Enter age:"))
if a<18:
    print("Minor")
if a<60:
    print("Adult")
else:
    print("senior citizen")
n=4
for i in range(1,n+1):
    print('* ' * i)

    