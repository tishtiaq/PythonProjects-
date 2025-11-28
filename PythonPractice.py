#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Nov 23 13:31:21 2025

@author: syedtariqishtiaq
"""

## Practice 

'''
heights = {'Tariq': 180, 'Ayesha': 140, 'Samin': 175, 'Zoe': 178}

x = 'Joe'
if 'Joe' in heights:
    print(heights['Joe'])

else:
    print(f'No data stored for {x}')


heights['Grandad'] = 190
print(heights)

del heights['Tariq']

for k in heights:
    print(k)
    '''
    
    
''' Write a function that returns True if a string passed 
as a parameter is a palindrome (reads the same forwards 
and backwards, like ‘rotator’ or ‘deified’), and False 
otherwise.
'''

def palindrome(word):
    
    
    wordbackwards = word[::-1]
    return word == wordbackwards

print(palindrome('rotator'))
print(palindrome('cuff'))




# Write a function count_evens(nums) that takes a list of 
# integers and returns how many numbers are even.

def count_evens(lst):
    evenlst = []
    for y in lst:
        if y % 2 == 0:
            evenlst.append(y)
        else:
            pass
    return len(evenlst)

print(count_evens([2, 3, 4, 6, 6, 6, 8]))


# Write a function first_last(t) that takes a tuple and 
# returns a new tuple containing only the first and 
# last elements.

def first_last(tup):
    return [tup[0]] + [tup[-1]]

tup = 2, 3, 4, 5
print(first_last(tup))



# Write a function add_student(students, name, age)
# that adds a student and age to a dictionary and 
# returns the updated dictionary.


firstdict = {'Tariq': 19, 'Ayesha': 21}   

def add_students(students, name, age):
    
    students[name] = age 
    return students

print(add_students(firstdict, 'Zoe', 52))



# Write a function sum_values(d) that returns the sum 
# of all values in a dictionary of integers.

def sum_values(d):
    lst = []
    for value in d.values():
        lst.append(value)
    
    count = 0
    for i in lst:
        count += i
        
    return count
print(sum_values({'a': 4, 'b': 3, 'c': 1}))


## Easier and cleaner version:
    
def sum_values2(d):
    return sum(d.values())

print(sum_values({'a': 4, 'b': 3, 'c': 1}))


# Write a function reverse_list(lst) that 
# returns a new reversed list without using
# .reverse().

def reverse_list(lst):
    return lst[::-1]

print(reverse_list([2, 3, 4]))



## Alternative way:
    
def reverse_list_woslice(lst2):
    new_lst = lst2[:]
    new_lst.reverse()
    return new_lst
    
print(reverse_list_woslice([1, 2, 3]))
      
    
    
# Write a function unique_items(lst) that 
# returns a list of all unique items from 
# the input list (no duplicates), preserving 
# order.


def unique_items(lst):
    unique_lst = []
    for x in lst:
        
        if x not in unique_lst:
            unique_lst.append(x)
            
    return unique_lst

print(unique_items([2, 3, 3, 4, 5, 5, 6]))


# Write a function get_price(prices, item) 
# that returns the price of an item from a 
# dictionary or "Not found" if the item is 
# missing.

def get_price(prices, item):
    if item in prices:
        return prices[item]
    
    else:
        return 'Not found'
        
shopping_list = {'Carrots': 2, 'Peas': 4, 'Pumpkin': 5}

item = 'Tomatoes'
result = get_price(shopping_list, item)

if result == 'Not found':
        print('Item not found')
else:
        print(f'The price of {item} is', result)

shopping_list['Tomatoes'] = 6


# Write a function group_by_first_letter(words) 
# that returns a dictionary where each key is 
# a letter and each value is a list of words 
# starting with that letter.

def group_by_first_letter(lst_of_words):
    
    dict1 = {}
    
    for w in lst_of_words:
        l = w[0]
        if l in dict1:
            v = dict1[l]
            print(v, w)
            new_v = v + [w]
            dict1[l] = new_v
 
            print(new_v, v.append(w))
        else:
            dict1[l] = [w]
    
    

    for key, value in dict1.items():
       print(key, '=', value)
       
    return dict1
        
        
lst = ['Abeeha', 'Tariq', 'Ayesha', 'Samin']

print(group_by_first_letter(lst))


# want it to return:
# {'A': ['Abeeha', 'Ayesha'], 'T': ['Tariq'], 'S': ['Samin']}


# Write a function swap_tuple_values(t) that 
# takes a 2-element tuple and returns a new 
# tuple with the values swapped.

def swap_tuple_values(t):
    
    swapped_t = t[1], t[0]
        
    return swapped_t

t = 2, 1
print(swap_tuple_values(t))


# What if we want to swap it for any length 
# tuple?


def swap_any_length(t):
    
    swapped_again = t[::-1]
    
    return swapped_again

x = 3, 2, 1, 5, 6, 7, 9, 200, 3
print(swap_any_length(x))


# Write a function flatten(lst_of_lsts) that 
# turns [[1,2],[3,4]] into [1,2,3,4]

def flatten(lst_of_lsts):
    for i in range(1, len(lst_of_lsts)+1):
        combined_lst = sum(i)
    
    return combined_lst


print(flatten([[1,2],[3,4]]))


print(id(t))













