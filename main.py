from utils.marks import marks
from utils.precantage import percentage
from utils.grade import grade
 

m1 = int(input("enter 1 number:"))
m2=int(input("enter2 number:"))
m3=int(input("enter2 number:"))

result1= marks(m1,m2,m3) 
print(result1)
total=int(input("enter2 number:"))
result2=percentage(total,m1,m2,m3)
print(result2)


percentage=int(input())
result3=grade(percentage)
# print("sum of ",a, "and",b,"is=",result1)
# result2=subtract(a,b)
# print("subtract",a,"and",b,"=",result2)

# result3=mul(a,b)



# print("multiplication",a,"and",b,"=",result3)

# result4=div(a,b)
# print("division",a,"and",b,"=",result4)
git remote add origin https://github.com/pugal32/backend.py.git
git remote add origin https://github.com/pugal32/backend.py.git
git branch -M main
git push -u origin main