#type and str
# age = 29
# print(type(age))

# name = 'Akshay'
# print(name)
# print(type(name))

# print('My Name Is:', name, 'Age is' + str( age))

#Math
# len
# password = '    1234'
# print(len(password))

# if len(password) < 8:
#     print("Password must be 8 characters")

#count
# text = """
# Python is easy to learn.
# Python is very userful and powerful.
# Many people love python
# """
# print(text)
# print(text.count("python"))

#Transfromations
# price = '1299,56'
# print(price)
# print(price.replace(',','.'))
# print('----------------------------------------------------')
# date = '2025/08/10'
# print(date)
# print(date.replace('/','-'))
# print('----------------------------------------------------')
# price2 = '$1299,56'
# print(price2)
# print(price2.replace('$','').replace(",","."))

#Convert the messy phone number into a clean number format with only digit
# ph_no = "+49 (176) 123-4567"

# convert = "00491761234567"

# print(ph_no)
# print(ph_no.replace("+","00").replace(" ","").replace("(","").replace(")","").replace("-",""))

#Concatenate Strings
# first_name = 'Akshay'
# last_name = 'Majithia'
# full_name = first_name+' '+last_name
# print(full_name)

# folder = "C:Users/Akshay/"
# file = "Orders.csv"

# full_path = folder+file
# print(full_path)

#Format fucntion
# name = 'Sam'
# age = 34
# is_student = False

# print("My name is " + name + ", I am " + str(age) + " years old, and student status is " + str(is_student)+".")
# print(f"My name is {name}, I am {age} years old, and student status is {is_student}.")

# print(f"2 + 3 = {2+3}")

#print(f" {{This Is Me}} ")

#Split Function
# stamp = "2025-08-10 08:54:10"
# print(stamp.replace("-","/").split(" "))

# csv_file = "123,Geroge, BI, 29"
# print(csv_file.split(","))

# print("123,56".replace(",","."))

# * Operator

# print("Ha"*3)
# print("="*30)
# print("Na"*3)

#Indexing and Slicing
text = "Python"
#extract the first charcter
# print (text[0])
# print(text[-6])
# #extract the last charcter
# print(text[5])
# print(text[-1])

# #Extract h
# print(text[3])
# print(text[-3])

#Slicing
#date = '2026-09-20'

#Extract Year
# print(date[0:4])
# print(date[:4])

#Extract Month
#print(date[5:7])
#print(date[-5:-3])


#Extract Date
# print(date[8:10])
# print(date[8:])

# Whiitespce cleanup
# text = " Enginnering"
# print((text.lstrip()))

# text = "Medical "
# print(text.rstrip())

# text = " Commerce "
# print(text.strip())


# text = "Data Engineering"
# print(text.strip())

# text = "###ABC###"
# print(text.strip("#"))

# text = " Enginnering"
# print(len(text))
# print(len(text.strip()))

# print(len(text) - len(text.strip()))

#Case conversion

# text = "python PROGRAMMING"
# print(text.lower())
# print(text.upper())

#Challange
# text = "968-Maria, ( D@t@ Enginnner ) ;; 27y  "
# output = "name: maria | role: data enginner | age: 27"

# text = text.strip().lower().replace("968-","name: ").replace(","," |").replace("(","role:").replace("@","a").replace(")","|").replace(";;","age:").rstrip("y")
# print(text)

# Seacrh
# phone = "+49-176-12345"
# print(phone.startswith("+49"))

# email = "maria@gmail.com"
# print(email.endswith("@gmail.com"))

# file = 'python.csv'
# print(file.endswith("csv"))

# print("@" in email)

phone1 = "+49-176-12345"
phone2 = "48-094-89765"
phone3 = "0048-654-16548"

# print(phone1[4:])
# print(phone2[3:])
# print(phone3[5:])

# print(  phone2.find("-"))

# print(phone1[phone1.find("-")+1:])

# print(phone2[phone2.find("-")+1:])

# print(phone3[phone3.find("-")+1:])

# validation
country = "India"
print(country.isalpha())

mobile = "887-85673"
print(mobile.isnumeric())