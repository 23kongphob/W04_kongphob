# if - else
a = 8
if a > 1 :
    print("ค่าเป็นบวก")
elif a == 0:
    print("ค่าเป็นศูนย์")
else:
    print("ค่าเป็นลบ")



# User Password
username = input("Username : ")
password = input("Password : ")

if username == "admin" and password == "1234":
    print("Login สำเร็จ")
else:
    print("Username หรือ Password ไม่ถูกต้อง")