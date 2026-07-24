numbers=[0,1,2,3,4,5,6,7,8]
index=0
const=1

while const!=0:
    if index<=8:
        while index < len(numbers):
             for i in range(index + 1):
                print("█", end="")
        
             print("")  
             index += 1
             if index==8:
                while index>=0:
                    for i in range(index + 1):
                        print("█", end="")
                    print("")
                    index-=1