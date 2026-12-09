a = "Hello"
print(a) # printing String

print(len(a)) #Length of String

print(a[0]) # Acessing the index 0 element

print("World" in a) # Returns False

if "world" in a:  #Checks with if condition
    print("Yes")  
else:
    print("No")

print("World" not in a) # Returns True 

for x in a :
    print(x, end="") # Loops through String

#---Modify Strings---
print()
print(a.upper()) # To UpperCase
print(a.lower()) # To LowerCase
print(a.strip()) # Removes the White spaces from begining to end 
print(a.replace("H","S")) #Replaces the String
print(a.split(",")) # Spliting into list

#--Slicing--
print(a[2:5]) # At specific location
print(a[:5]) #Slicing from begining
print(a[2:]) # Slicing from specific to end
print(a[-5:-2]) #Negative Slicing

#--Concatenation--
b="World!"
print(a + " " + b)

#--Format Strings--
print(f"The {b} is yours!")

#Placeholders
print(f"The world has {365} days!")



