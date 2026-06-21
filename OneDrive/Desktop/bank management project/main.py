import json
import random
import string
from pathlib import Path
# json storer data in form of dictonary
class Bank:
    database = "database.json"
    # data is dummy data , we create dummy to reduce the enhance smoothness
    data = []
    if Path(database).exists():

        with open(database) as fs:
            # we read data and load to dummy data
            data = json.loads(fs.read())
    @classmethod 
    # this is class method and we dont need object 
    def __update(cls):
        with open(cls.database,'w') as fs:
            fs.write(json.dumps(cls.data)) # this will update the dummy data into json file
    def deposite_money(self):
        accno  = input("tell me you accno:")        
        pin  = int(input("tell me you pin:"))  
        #list comprision to check accno and pin in dummy data
        userdata = [i for i in bank.data if i['Account Number']==accno and i['pin']==pin]
        # because an empty list return false , it will happen if match is not found 
        if not userdata:
            print("sorry not found")
        else:
            amount  = int(input("how much money you want to deposite"))
            # this change will also refelect on jason databse along with dummy data (deep copy technical change)
            userdata  [0]['balance'] +=amount
            self.__update()
            print("balance update successfully")
    def withdraw_money(self):
        accno  = input("tell me you accno:")        
        pin  = int(input("tell me you pin:"))
        userdata = [i for i in bank.data if i['Account Number']==accno and i['pin']==pin]
        if not userdata:
            print("sorry not found")
        else:
            amount  = int(input("how much money you want to withdrew"))
            
           
            if amount> userdata[0]['balance']:
                print("insufficent balance")
            else: 
                userdata  [0]['balance'] -=amount
                self.__update()

                print("balance update successfully")
        

           
    # this private class method will genterate random number and alphabate and concanite it aand return number
    # this method is capable of generating method automatially when user enter the number
    @classmethod
    def __accountgenerated(cls):
        alpha = random.choices(string.ascii_letters,k=8)
        num =   random.choices(string.digits,k=4)   
        acc= alpha+num
        random.shuffle(acc)
        return "".join(acc) 
    def update_details(self):
       
        accno = input("tell me your accno: ")
        pin = int(input("tell me your pin: "))
        userdata = [i for i in bank.data if i['Account Number'] == accno and i['pin'] == pin]
        
        if not userdata:
            print("sorry not found")
        else:
            print("you can't change bank balance, account number and age:")

            newdata = {
                "name":  input("enter your new name or press enter to skip: "),
                "email": input("enter your new email or press enter to skip: "),
                "pin":   input("enter your new pin or press enter to skip: ")
            }

            if newdata['name'] == "":
                newdata['name'] = userdata[0]['name']
            if newdata['email'] == "":
                newdata['email'] = userdata[0]['email']
            if newdata['pin'] == "":
                newdata['pin'] = str(userdata[0]['pin'])

            for key in newdata:
                if key == "pin":
                    userdata[0][key] = int(newdata[key])  # pin stored as int
                else:
                    userdata[0][key] = newdata[key]       # name/email stay as str

            Bank.__update()  # lowercase instance, not Bank.update()
    def delete_account(self):
        accno = input("tell me your accno: ")
        pin = int(input("tell me your pin: "))
        userdata = [i for i in bank.data if i['Account Number'] == accno and i['pin'] == pin]
        if userdata==False:
            print("not found")                 
        else:
            print("areyou surer you want to delete")
            check = input("press Y for yes or Nfor no")
            if check =="Y":
                index = Bank.data.index(userdata[0])
                Bank.data.pop(index)
                Bank.__update()
    def show_details(self):
        accno = input("tell me your accno: ")
        pin = int(input("tell me your pin: "))
        userdata = [i for i in bank.data if i['Account Number'] == accno and i['pin'] == pin]
        if userdata ==False:
            print("not found")
        else:
            for i in userdata[0]:
                print(f"{i} -{userdata[0][i]} ")    



                       
    def create_user(self):
        info = {
            "name": input("tell user name:"),
            "age":int(input("tell user age:")),
            "email":input("tell user email:"),
            # we need to generate account number
            "Account Number": self.__accountgenerated(),
            "balance": 0,
            "pin":int(input("select pin:"))
        }    
        if info["age"] <12 or len(str(info["pin"]))!=4:
            print("sorry we cannot create account")
        else:
            Bank.data.append(info)
            self.__update() # we can still access private method inside the class      
# creating obj  bcs obj have power to call methods        
bank = Bank()        






print("press 1 for creating a account:")
print("press 2 for depositing money in account:")
print("press 3 for withdraw a money:")
print("press 4 for deatials of a user:")
print("press 5 for updating a user details:")
print("press 6 for deleating a account:")




res = int(input("tell you response:"))
while True:

    if res ==1:
        bank.create_user()
    elif res ==2:
        bank.deposite_money() 
    elif res ==3:
        bank.withdraw_money()
    elif res ==4:
        bank.show_details()    

    elif res ==5:
        bank.update_details()
    elif res ==6:
        bank.delete_account()
    elif res ==0:
        break 
    else: 
        print('invalid input try again:')         

