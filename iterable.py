# # Iterable objects and range
# # string dict tuple list range map filter
# range_obj = range(3)
# print("range_obj: ", range_obj)

# text = "MIT"
# for letter in text:
#     print(f"letter: ", {letter})

# for ele in range_obj:
#     print(f"the element: {ele}")
# ##DICTIONARY
# person = {"name": "Justin", "age": 19, "married": False}
# person_obj = dict(name = "Justin", age = 19, married = False)
# print(f"the person: {person}")
# print(f"the person_obj: {person_obj}")

# # name person_obj["name"]
# # method: get()

# name = person_obj.get("name")
# hobby = person_obj.get("hobby")
# balance = person_obj.get("balance", 0)

# print(f"the name: {name}, hobby: {hobby}, and balance: {balance}")

# del person_obj["married"]
# for key in person_obj:
#     print(f"the key: {key} and value {person_obj.get(key)}")

#ERROR HANDLING-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=

car_dict = dict(name = "Toyota", year = 2026, electric = True)

try: 
    print("passed here")
    result = car_dict["origin"]
    print('result: ' , result )
except KeyError as err:
    print("No origin state property found: ", err)
else: 
    print("Executed successfully without errors")
finally: 
    print("Final closing logic")