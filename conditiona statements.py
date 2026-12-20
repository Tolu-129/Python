name = input("enter name: ")
age = int(input("enter age: "))
height = float(input("enter height : "))

print(name)
print(age)
print(height)


print(type(age))

if age >= 18:
    print("You can vote")
else:
    print("You cannot vote")

    #0-5 - infant
    #6-12 - child
    #13-19 - teenager 
    #20-125 - adult

    if age >=0 and age <= 5:
        print("infant")
    elif age >= 6 and age <= 12:
            print("child")

    elif age >= 13 and age <= 19:
            print("teenager")

    elif age >= 20 and age <= 125:
                print("adult")
                
