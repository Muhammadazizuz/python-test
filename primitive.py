print("=-=-=-=-=-=-=-=-=-=-=-=-=-")

count = 100
print("count: ", count)

print(type(count))

#result1 = count.bit_count()  # state
result2 = count.numerator  # method
print(result2)

print("-=-=-=-=-==STR=-=-=-=-=-=")

course = "AI FULLSTACK"
result3 = type(course)
print(f"type of the class : {course}")
result = course.title()
print(result)
print(course.upper())
print(course.capitalize())
print(course.lower())
print(course.find("C"))
print(course.replace("AI", "AGENTIC"))

print("-=-=-=-=BOOL-=-=-=-=-=-=")

y = input("value for y: ")
print("y: ", y)

natija = y.isnumeric()
print(f"the input value is numeric: {natija}")

#Truthy : True non-zero nums "str"
#Falsy : False 0 None ""

test_falsy = ""
print("test_falsy", bool(test_falsy))

test_truthy = "aaa"
print("test_truthy", bool(test_truthy))