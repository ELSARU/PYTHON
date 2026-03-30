# this is a comment
"""
this is a multi-line string/comment
"""

# VARIABLES: host references to something stored in memory
age = 12 # variable
name = "Eslyne arusa"
name = "arusa" # variable overriding
weight = 20.5
output =""  


"""
DATATYPES
  -NUMBERS : integers, float ,complex
  -TEXT: strings str()
  -LIST: list, set, tuple, dictionary

"""
#integer: int()
numberOne = 20 #interger
output = type (numberOne)# checking the data types

numberTwo = 100000000000000
output = type (numberTwo)

output = numberOne
output =numberTwo

"""
ARITHMATIC OPERATIONS:
 -addition(+)
 -subtraction(-)
 -multiplication(*)
 -division(/)
 -power(**)
 -floor division(//)
 -modulus(%)
 """
x = 10
y = 12
output = x + y #additon
output = x * y #multiplication
output = x - y #subtraction
output = x / y #division
output = x // y #floor division
output = x % y #modulus


"""
ASSIGNMENT OPPERATOR 
=, +=, /= ,**=, %= 
"""
X = 10
# x = x 1 addition
X = X-1
X += 1
x = x * 3
x *=3
x //=3
x += 3
x /=3
x %=3


"""
COMPARISON OPPERATORS
 -equal to(==)
 -not equal to(!=)
 -Less than (<)
 -greater than(>)
 -greater than or equal to(<=)
 -less than or equal yo (<=)
"""
x = 100
y = 90

output = x < y
output = x > y
output = x <= y
output = x >+ y
output = x ==y
output = x != y

output =x

"""
BOOLEAN OPERATORS
 -and( is strict eg true + true =true but true+fales = false)
 - or(is linient)
 - not
 """
age =12
weight = 20.5

output = (age>18 and weight<10)
output = (age>18 and weight<10)



"""
STRINGS: 
    - list of characters
    -  surrounded by either '', "" or """ """
    - immutable 

"""

name ="@John#Doe"
output = name
output = type(name)
output = name[1] #accessing an element using index position
output = name[0:5] # slicing
# output = name[2:]
name = "Chronicals of Nania" 
output = name [1: 8: 3]# slice with a step (it only count )

name = "Chronicals of Nania" 
output = name.upper() # string methods
output = name.lower()
output = name.find("Nania")
output = name[14:]
output = name.count("a")

name="Eslyne"
location=" Estlands"


output = f"i am watching the {name}  {location}"
"""
FUNCYIONS:
 - do something( single purpose group of statemens)
 
 types:
     -lambda function ( anonymous function
     - parametrized
     -non parameterized
     )"""
#lambda:  params:  expresion
summation = lambda x,y,z : x+y+z
stringNumber = lambda x: str(x)
output= 100
output =type(output)
output = summation(2,3,5)

# paramaterized functions:
def greetings():
    print("good afternoon world")
    
    greetings()
def welcomeGreetings (firstName, lastName):
 print(f"Welcome {firstName} {lastName}")



def moringRoutine():
  print(" Get out of bed")
  print(" Brush my teeth") 
  print("Drink water") 
  print("read a book")
  print(" do house chore")
  print(" take a  bath")
  print(" prepare for classes")

  # caling the function
  # prepareEggs()

  # parametrized function

def checkWeather():
   print("the Weather is chilly")

checkWeather()

def  sundayRoutine():
      print(" get out of bed")
      print("recite a prayer")  
      print("do personal cleaning")
      print("take breakfast")
      print("walk to church")

def student (name , age, course):
       studentID = F"{"name"} {"age"} {"course"}"
       print(f" Sudent is called: {name} is {age } is currently doing {course}")
student("ken" ,12,"coloring")


def morningRoutine():
    print("Get our of bed")
    print("brush my teeth")
    print("Drink water")
    print("read a book")
    print("do chores")
    print("REST!")

def prepareEggs():
    print("crack 2 eggs")
    print("separate the yolk")
    print("warm the pan")  
    print("pour tea spoon of cooking oil")  
    print("preprare the egg yolk for 3 min on both sides")
    print("EAT!")    

# calling the function
prepareEggs()

# parametrized function
def welcomeHome(name):
    jina = name
    print(f"Welcome home {name}")


x = 1 + 1 
num = 20 + 39

def addition(x, y):
    total = x + y #local variable 
    print(f"==>> {total}")

welcomeHome("John")

addition(24,24)
 




puppyName = "Buddy"

def takePetToVet(petName):
    print(f"{petName} is headed to the VET!")

takePetToVet(puppyName)

"""
 DICTIONARIES
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 """
print("==================")
print(output) # standard output
print("==================")







