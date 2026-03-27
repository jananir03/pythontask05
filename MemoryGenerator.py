# memory optimization using yield
def square_generator(num1):
    for i in range(1,num1+1):
        yield i*i

a=square_generator(5)
print(a)
for i in a:
    print(i)

# Normal list
def memory(num):
    value=[]

    for i in range(1,num+1):
        value.append(i*i)
    return value

final_list=memory(10)
print(final_list)