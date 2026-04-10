z= "hello Jake"
x, y, z =[ 1, 2, "Hello Jake"]
print (x,z)
#lists
fruits = ["mango","apple","banana","strawberry"]
numbers = [1,2,3,4,5,6,7,8,9]

#insert
fruits.insert(1,"pear")
print(fruits)

#pop
fruits.pop(1)
print(fruits)

#get the length
print (len(fruits))
print (fruits)

# add
fruits.append("tomato")
print (fruits)

# reverse
fruits. reverse()
print (fruits)
#sort arranges in alphabetical order
fruits.sort()
print (fruits)
fruits.sort(reverse=True)
#remove
fruits.remove("tomato")
#change value
numbers[1] = "onions"


#tuples is unchangeable lists
#create tuple used parenthesis
fruits2 = ("mango","apple")
#single value needs a trailing comma
fruits2 =('Apples', type(fruits2))
# cannot be changed
fruits2[1] = "oranges"
# del to delete tuples hence when run becomes undefined.

#set is a collection of unordered and unindexed.
# create set using {}
fruits_set = {'Apples','oranges','mango'.upper()}
# check if it is in set
print ('Apples'in fruits_set)
#remove
fruits_set.remove('mango')
#add
fruits_set.add('blueberries')
#clear the set remains but the set remains empty
fruits_set.clear()
# del actually deletes the set
# you cant add anything that is already there. does not results in ERROR but it just does not return.



# A dictonary is a collection ehich is unordered, changeable and indexed.
