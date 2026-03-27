def system_config(**a):
    for key, val in a.items():
        print(key,val, sep=":")

system_config(mode="debug", version=1.0)
