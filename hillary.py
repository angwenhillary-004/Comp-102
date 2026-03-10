import random 

days=["Monday","Tuesday","Wednesday","Thurday","Friday","Saturday","Sunday"]
rain_probabilty=0.3

for day in days:
    if random.random()<rain_probabilty:
        print(f"{day}, Rain")
    else:
        print(f"{day}, No Rain")