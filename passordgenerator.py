# password generator
import random
lowercase="abcdefghijklmnopqrstuvwxyz"
uppercase="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
number="0123456789"
symbol="!@#$%^&*()_-=+?><"
all_case=lowercase+uppercase
all_case2=lowercase+uppercase+number
all_case3=lowercase+uppercase+number+symbol
length = int(input("enter the length of passowrd="))                        #Taking length of password
print("difficulti_level :-\n 1 = Easy \n 2 = Medium \n 3 = Strong")         #Diffculti level
difficulti_level=int(input("input the difficulti_level : "))
if(difficulti_level==1):
    password = ''.join(random.sample(all_case,length))
elif(difficulti_level==2):
    password = ''.join(random.sample(all_case2,length))
elif(difficulti_level==2):
    password = ''.join(random.sample(all_case3,length))
print("password develop is -:",password)