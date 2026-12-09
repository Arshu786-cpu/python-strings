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