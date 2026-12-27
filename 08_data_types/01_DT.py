# numeric type 
#integer
a=10
print(a)
print(type(a)) #it shows the data type of a

#float
b=10.8
print(b)
print(type(b))

#complex
c = 5 + 7j
print(c)
print(type(c))

# string
name = "Adithya"
department = "CSE"
Discription = "Learning python"

print(name,department,Discription)
print(type(name))

# String indexing
language = "PYTHON"

print(language[1])
print(language[2])
print(language[-1])
print(len(language))

#boolean
seats_available = True
payment_completed = False

print(seats_available)
print(payment_completed)
print(type(seats_available))

# List []
shop = ["milk","bread","eggs"]
print(shop)
print(shop[0]) #at 0 index em undho print chesthadhi
print(type(shop)) #dhani data type ni chepthadhi

#modify the list we use .append 

shop.append("rice") #rice ni listlo ki add chesthadhi

shop[1]="water bottle" #index 1lo unna bread ni replace chesi water bottle ani rasthadhi
print(shop)

#tuple ()
screen_resolution = (1920, 1080)

print(screen_resolution)
print(screen_resolution[0])
print(type(screen_resolution))

aa = (10)
bb = (10,)

print(type(aa))
print(type(bb))

# set { }
visitors = {"Rahul", "Ravi", "Rahul", "Priya"}

print(visitors)
print(len(visitors))
print(type(visitors))

#dictionary {key:values}
employee = {"name":"adithya","emp_id":556,"salary":35000}
print(employee["name"])
print(employee["salary"])
print(type(employee))


