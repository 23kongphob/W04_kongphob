# Dictionary
phone_book = {}
phone_book2 = {}

# สร้างค่าใน dict
student = {
    "name" : "Somying",
    "Gender" : "Male",
    "age" : "99",
    "tel" : "099-999-0909"
}

# ลบค่าใน Dict
# del student["age"]
remove_value = student.pop("age","none")
print(student)







# student["age"] = 24
# print(student["age"])


# print(student["name"])
# name_student = student.get("name","ไม่มีข้อมูล")
# print(name_student)



# room_number, capacity, equipment, teacher,
# class_room = {
#     "room_number" : "R302",
#     "capacity": 30,
#     "equipment" : ["โปรเจ็กเตอร์", "คอมพิวเตอร์", "เครื่องขยายเสียง"],
#     "teacher" : {
#         "name" : "อาจารย์หนุ่ย",
#         "subject" : "คอมพิวเตอร์",
#         "tle" : "099-999-0909"  
#     }
# }

# print("ข้อมูลห้องเรียน:", class_room)
# class_room_check = class_room.get("room_number","ไม่มีข้อมูล")
# print(class_room_check)