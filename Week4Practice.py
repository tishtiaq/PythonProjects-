#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Oct 22 18:24:36 2025

@author: syedtariqishtiaq
"""
'''
### Week 4 Practice Notes

### 1: Lists

x = [] # empty list
# divide a number by two repeatedly, rounding down,
# storing each value obtained in the list x
i = 375
while i > 0:
    x.append(i)
    i //= 2

print(x)


y = [5, 3, 5675, 90877567, 'string']

y.append('tariq')
print(y)

### 2: Mutables and Immutables Types

a = [1, 2, 3] 
b = a        
b[0] = 4      
print('a =', a)
print('b =', b)  ### This happens as lists are mutable types

def increment(v):
    v += 1

a = 5
increment(a) 
print(a)


def add_start_to_end(v):
    
    v.append(v[0])


a = [5, 6, 7]
add_start_to_end(a)
print(a)

### 3: Slicing and combining lists


a = [1, 2, 3, 4]
b = a[:]         ### Makes a copy of the list a (without changing a)
b[0] = 69

print('the value of a is', a)
print('the value of b is', b)


print(a[0:2])


a = [1, 2, 3]
b = [4, 5, 6]
c = a + b     ### Adds lists together
print(c)
print(2*a + 3*b)  ### And can form linear combinations 



a = [1, 2, 3, 4, 5, 6]

# Keep first and last elements in the same place,
# reverse the order of other elements
print(a[:1] + a[-2:0:-1] + a[-1:])

### ^^changes the order of the list: we get [1, 5, 4, 3, 2, 6]


def faro_shuffle(input):
    halflength = len(input)//2
    output = input[:]
    output[::2] = input[:halflength]
    output[1::2] = input[halflength:]
    return output 


start = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']
print(faro_shuffle(start))

    
def inverse_faro(input):
    
    return input[::2] + input[1::2]

start = ['A', 'E', 'B', 'F', 'C', 'G', 'D', 'H']
print(inverse_faro(start))

'''
### Looping over lists 

a = [17, 19, 23, 29, 31, 37, 41, 43]

s = 0

for x in a:
    s += x
    print('This element is', x, '; cumulative sum is', s)
    

for i, x in enumerate(a):
    # i is set to the index,
    # x is set to the element value
    print('Element', i, 'is', x)
    
    
a = [1, 2, 3]

for i, x in enumerate(a):
    a[i] = x + 1

print(a)
    
    
a = [16, 2, 4, 8, 1, 32]
print('sum is', sum(a), ', maximum is', max(a), ', minimum is', min(a))

print(sorted(a))  ## orders elements 
    
print(sorted(a, reverse=True))   ## reverse order 
    
    
def last_digit(v):
    return v%10

print(sorted(a, key=last_digit)) ## sorts according to the last digit







