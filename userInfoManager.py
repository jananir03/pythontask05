
def create_user():
    details={}
    list1=[]
    while True:
        name=input("enter name:")
        if name=='quit':
            break
        name=name.title()
        age=int(input("enter age:"))
        role=input("enter role:")
        role=role.title()
        details={'name':name, 'age':age, 'role':role}

        list1.append(details)

    for i in list1:
        print(i)
    

create_user()


