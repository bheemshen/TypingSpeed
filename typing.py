from time import *
import random as r

print(time())

def mistake(paratest,usertest):
    error = 0
    for i in range(len(paratest)):
        try:
            if paratest[i] != usertest[i]:
                error = error + 1
        except:
            error = error + 1
    return error        

def speed_time(time_s,time_e,userinput):
    time_delay = time_e - time_s
    time_R = round(time_delay,2)
    speed = len(userinput)/time_R
    return round(speed)

while True:
    check = input("Ready to test = Yes/No ")
    if(check == "Yes" or "yes"):
        test = ["Bheem shen is a Developer and he want to become a data Scientist in his life",
        "Ram is a good Boy and he also is best friend of Bheem shen",
        "Bolo Ramchandra Bhagawan ki jai"]
        test1 = r.choice(test)
        print("***** Typing Speed *****")
        print(test1)

        print()
        print()

        time_1 = time()
        testinput = input(" Enter : ")
        time_2 = time()

        print("Speed : ",speed_time(time_1,time_2,testinput),"W/Second")

        print("Eooro :",mistake(test1,testinput))
        
    elif(check=="No" or "NO"):
        print("Thank a lot for This !")
        break
        
    else:
        print("Wrong Input ...")