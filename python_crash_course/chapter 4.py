# exercises 4.1
#pizzas = ["Hawain", "Pepperoni", "Chicken", "Meat", "Cheese"]  
#for i in pizzas:
#     print(f"I love,{i} pizza") 

#print(f"I really love pizza")

#exercise 4.2
#animals= ["Cat", "Lion", "Jaguar"]
#for animal in animals:
#    print(f"{animal.title()}: would be a great pet")
#print(f"all these animals are in the cat family")

#exercise 4.3

#numbers = list(range(1,1000000))
#print(min(numbers))
#print(max(numbers))
#print(sum(numbers))

# exercise 4.6
#for values in range(1,20, 2 ):
 #print(values)

#exercise 4.7
#for values in range(3,30,3):
 #   print(values) 

#exercise 4.8
#cubes = []
#for value in range(1,11):
 #   cube = value**3
  #  cubes.append(cube)
#print (cubes)

#cube comprehension
#cubes = [value**3 for value in range (1,11)]
#print(cubes)

#Practice
#prices = [12000, 25000, 18000, 42000, 31000, 9000]

#def total_expensive_cars(prices):
 #   total = 0
  #  for values in prices:
   #     if values > 20000:
    #        total = total + values
    #return(total)

#print(total_expensive_cars(prices))

# More Practice
#squared = [number ** 2 for number in range(2,21,2)]
#print(squared)

# more practice
#mileage = [5000, 12000, 8000, 25000, 6000, 31000]
#mile =  [value / 1000 for value in mileage if value < 10000 ]
#print(mile)


#====LEET CODE=====#
# two sum challenge
#def two_sum(num, target):
   
 #  seen = {}
     
  # for index, value in enumerate(num):
   #    needed = target - value
   #if needed in seen:
    #   return seen[needed], index
   #seen[value] = index

#CONTAINS DUPLICATE
class Solution(object):
    def containsDuplicate(self, nums):
         seen = {}
         for index, value in enumerate(nums):
              if value in seen:
                 return True
              seen[value] = True
         return False
                 