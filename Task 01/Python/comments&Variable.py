# Comments in Python 

# comments are something that is not executed by interpreter.Means comments lines are ignored by the python interpreter
# we have to use # to comments a line 
# Multiline comments are not available in python but we can
# achieve it by using Doc String “”” Multiline ”””


# Variable in Python  

# In python variable are used as a storage to thing in python
# You can write anything as a variable name 

# E.g 

name = "john "
Age = 12

# Python is a Dynamically-Typed Language with Optional Type Hinting

# Python is a dynamically-typed language, which means that it does not enforce the data type of a variable at compile time. Instead, the data type is determined at runtime.

# However, Python 3.5 and later versions also support optional type hinting, which allows developers to add type annotations to their code to specify the expected types of variables, function parameters, and return types.

age : int = input("Enter your age : ")
print(f"your age is {age}" )
print(f"type of age is {type(age)}")

x : int = 10
y: str = "Hello"

