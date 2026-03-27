with open("team_data.txt","w") as f:
    f.write("Team Details \n")
    f.write("Name is Anthony. \n")
    f.write("Age is 30. \n" )
    f.write("Role is Project Manager. \n")
    
with open("team_data.txt") as t:
    print(t.read())

    t.close()

    if t.closed:
        print("File is closed now")
    else:
        print("File is open")
    
