import json
import os 

files=os.listdir("./")

while True:
    username=input("username: ")
    for file in files:
        if file==f"{username}.json":
            password=input("password:")
            with open(f"{username}.json") as f:
                      jsondata=f.read()
                      jsonobj=json.loads(jsondata)
                      if jsonobj["password"]==password:
                         print("login!")
                      else:
                        print("invalid password") 
            
                      

