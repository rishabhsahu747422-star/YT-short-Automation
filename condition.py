"""num = 5
if num % 2 == 0 :
    print("even number")
    print("yes")
else :
    print("odd number")    

num = 0 
if num > 0 :
    print("It is positive number")
elif num < 0 :
    print("It is negative number")
else :
    print("It is an zero")


age = int(input("Enter your age : "))
if age >= 18 :
    print("Eligible fordrving license")  



temp = int(input("enter the temp:"))
if temp >30 :
    print("Turn on the air conditioner")
elif temp <10 :
    print("Turn on the heater")
else :
    print("temp is comfortable") 

age = int(input("entet your age : ",))
if age <12 :
    print("the ticket cost is 150/-")
elif age >=60 :
    print("the ticket cost is 200/-")
else :
    print("the regular ticket price is 300 ")  

word = str(input("Enter the weather: ",word.tittle()))
if word =="Raining" :
    print("take an umbrella")
elif word =="snowing" :
    print("wear boots")
else :
    print("enjoy your day") """

#  3rd day

"""

marks =[34,56,12,90,65]
s1,s2,s3,s4,s5 =marks

print(s1,s2,s3,s4,s5)
  

#method of list
marks =[34,56,12,90,65]
marks.append(97)     #last me element add karna
marks.insert(3,126)  #(position,element) addtion in the position
print(marks.index(97))
marks.pop(0)
marks.pop()             #use to delete the last element
print(marks)

saveMarks = marks

marks.append(81)
marks.pop(1)

 """

# type of copy
#reference copy
#shallow copy
#deep copy


"""age = [23,34,12,[21,45,76]]
newage = age.copy()
age.append("hello")
age[3][2] = 60


print(newage)
 """

## list, tuple ,set ,dict
#dictionary

"""details = {"name":"Rishabh","age":20,"email":"rishabhsahu@gmail.com" }
print(details)

me = {"name":"rs","age":23,"age":45}
me["name"] = "sr"
print(me)

print(me.get("height","i have no idea"))

details = {
    "name": " rish",
    "age" : 20 ,
    "addr" : {"pin":462010, "city " : "bpl"}
    }

print(details.get("addr").get("pin"))   """

#keys
#values