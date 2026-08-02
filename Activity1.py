basket1={'Apple','Banana','Watermelon','Muskmelon','Pear'}
basket2={'Apple','Banana','Mango','Grapes','kiwi'}
print('Basket1 is ',basket1)
print('Basket2 is ',basket2)

basket2.add('Orange')
print('Basket2 after adding orange',basket2)

common_fruit=basket1.intersection(basket2)
print('fruit in both the basket',common_fruit)

import array as arr
fruit_count=arr.array('i',[3,5,2,4])
print('fruitcount array ',fruit_count)
fruit_count.insert(0,1)
fruit_count.append(6)
print('fruitcount after adding items',fruit_count)
count_of_four=fruit_count.count(4)
print('number of tim four appear',count_of_four)
fruit_count.reverse()
print('reversed fruit count array',fruit_count)
print('basket1 fruits',basket1)
print('basket2 fruits',basket2)
print('shared fruit',common_fruit)
print('fruits count',fruit_count)