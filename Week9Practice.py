#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Nov 28 11:49:44 2025

@author: syedtariqishtiaq
"""

## Week 9 Practice 


# Modules


b = [4, 5, 6, 7]
b2 = b

print(id(b) == id(b2))




import copy 

a = [[1,2], [3, 4], [5, 6]]

b = copy.deepcopy(a)

print(b[0][0])

b[0][0] = 5  # Modify an element of an element of b
print(a)     # a is unchanged.

print('IDs of a:',id(a),',', id(a[0]),',', id(a[1]))
print('IDs of b:',id(b),',', id(b[0]),',', id(b[1]))

print(b[0][0])




import itertools

for p,n in itertools.pairwise([5, 8, 3, 0, 2, 1]):
    print(p, n)
    
    
from itertools import batched 

for a, b, c in batched([1, 2, 3, 4, 5, 6], 3):
    print(a, b, c)



# Combinations gives all the combinations of n items 
# in a list l (and permutations does the similar thing)

# We can display all the ways of selecting three coins 
# of value 50p, 20p, 10p, 5p, 2p, 1p.

import itertools

for c in itertools.combinations([50,20,10,5,2,1], 3):
    print(c)



# Complex numbers:
import cmath

# Create a complex number
z = complex(1, 2)

# Display its type
print(type(z))

# Display the number
print(z)
print(z.real)
print(z.imag,'i')

print(abs(z))
print(cmath.phase(z))  # phase is the argument


import itertools as it    # import itertools with 'it' 
                          #  abbrevation

# use abbreviated form of module name

for x in it.combinations('abc', 2):
    print(x)

# Import specific function
from itertools import combinations

# no prefix needed!
for x in combinations('abc', 2):
    print(x)
    
    
# Defining our own modules:
'''
def square(v):
    return v*v

def cube(v):
    return v**3

This code above we save elsewhere under the name 
powers.py
'''

import powers

print(powers.square(2))
print(powers.cube(4))











