n=int(input("enter number of students:"))
marks=[0]*n
valid=0
fail=0
for i in range(n):
    marks[i]=int(input("Input Marks:"))
for i in marks:
    if i>=90 and i<=100:
        print(i,"->Excellent")
        valid+=1
    elif i>=75 and i<=89:
        print(i,"->Very Good")
        valid += 1
    elif i>=60 and i<=74:
        print(i,"->Good")
        valid += 1
    elif i>=40 and i<=59:
        print(i,"->Average")
        valid += 1
    elif i>=0 and i<=39:
        print(i,"->Fail")
        valid += 1
        fail += 1
    else:
        print(i,"->Invalid")
print("Total Valid Students:",valid)
print("Total Failed Students:",fail)
"""
->personalized logic condition:
->based on my registration number last two digits:
  1.calculating last two digits sum.
  2.find the reminder of the marks with resultant sum if they are valid else no change.
  3.adding the resultant remainder to the marks.
  4.Displaying the final List.
"""
regno=int(input("Enter your last two digits of your registration number:"))
sum=0
for i in range(2):
    sum+=(regno%10)
    regno//=10 #as we are considering the last 2 digits only, 2 iterations will give the sum so range=2
final_list=[0]*n
for i in range(n):
    if sum>0:
        if marks[i]<0 or marks[i]>100:
            final_list[i] = marks[i]
        else:
            temp = marks[i] % sum
            final_list[i] = marks[i] + temp
    else:
        print("No change in the marks")
        final_list[i] = marks[i]
print("The marks list after personalization:",final_list)