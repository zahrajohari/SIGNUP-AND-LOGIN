import json
try:
    while True:
        dict={}
        name=input("name:")
        family=input("family:")
        username=input("username:")
        password=input("password:")
        dict["name"]:name
        dict["family"]:family
        dict["username"]:username
        dict["password"]:password
        acc=("json.dumps(dict),indent=len(dict)")
        with open(f"{username}.json","w") as file:
         print(f"account{username} sakhte shod!")
except KeyboardInterrupt:
   print("barname close shod") 