# # Below is the illustration on how to write functions in python
# # def greet():
# #     print("kaise ho")
# #     # pass : using pass inside a function means look this function doesnt return anything

# # greet() #here we called the function


# # def check_weather():
# #     temperature = 16

# #     if temperature > 25:
# #         print("Its cold")
# #     else:
# #         print("Idk")

# # check_weather()

# # def greeting(first_name, last_name):
# #     print(f"Hello,{ first_name}{last_name}")

# # greeting("Shubham", " Jha")
# # greeting("Jha", " Shubham")

# # def calculate_total(price, tax_rate, discount):
# #     tax = price * tax_rate
# #     final_price = price + tax - discount
# #     print(f"Total: ${final_price}")

# # #Order Matters!!!
# # calculate_total(price=100,tax_rate=0.08,discount=10)



# # # {
# # def calculate_total(price,discount):

# #     # default values
# #     tax_rate = 0.08
# #     # discount = 10 #Locally declared , cant be used outside the Function



# #     #calculation 
# #     tax = price * tax_rate
# #     final_price = price + tax - discount

# #     #print the final price
# #     print(f"Total: ${final_price}")

# # calculate_total(price=100, discount = 10)
# # }


# #Outside the fucntion the discount var is not declared

# # discount



# # def add_print(a,b):
# #     print(a+b)

# # add_print(a=5,b=5)

# # def add_return(a,b):
# #     return a+b

# # result = add_return(a=5,b=10)

# # print(result)


# # def calculate_area(width,height):
# #     area = width * height
# #     area = area * 1.05
# #     return area

# # # Store the returned value
# # room_area = calculate_area(10,12)
# # print(f"Room Size: {room_area} sq ft")

# #Returning Multiple Values

# def simple_function():
#     numbers =  [1,2,3,4,5]
#     first_number = numbers[0]
#     last_number = numbers[-1]

#     return first_number, last_number

# first_number, last_number = simple_function()

# print(first_number)
# print(last_number)