def calculate_total(*numbers):
    total=0
    total=sum(numbers)
    count=len(numbers)
    avg=total/count

    print("total is:",total)
    print("Average is:", avg)


calculate_total(1,2,3)

calculate_total(4,5,6,7,1,2)