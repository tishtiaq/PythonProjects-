#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Oct 26 12:22:44 2025

@author: syedtariqishtiaq
"""

### Week 5 Practice Notes
'''

s = 'Hello'

if 'ell' in s:
    print('The substring ell occurs in', s)

if 'h' not in s:
    print('The substring h doesn not occur in', s)
    
### ^ uses the 'in' and 'not in' command to detect substrings

s = 'Hello'
w = 'world'
# + concatenates strings,
# * concatenates copies of a single string
print(s + ' ' + 2*w)


s = 'Hello'
print(s[0]) # first character is index 0
print(s[1:3]) # 2nd and 3rd characters
print(s[::-1]) # backwards
print(len(s))


### ^^ can chop and mix strings like with lists and tuples


s = 'Hello'
for c in s:
    print(c)
    
    
s = 'Hello'
s = 'h' + s[1:]  # reassign s to a new string, replacing the first letter with 'h'
print(s)

### ^^ strings are immutable so new string needed to be created


m = 'My name is'
n = 'Your' + ' ' + m[3:] + ' ' + 'Tariq'

print(n)



s = 'Hello'  # s is a string
l = list(s)  # l is a list, converted from a string

print(l)
print(l[1])

### ^^ converts a string to a list


from math import pi

s = f'The value of pi is {pi}'
print(s)


number_modules = 8
credits = 20

s = f'you have {number_modules} modules, totalling {credits*number_modules} credits'
print(s)



number = 5262
print(f'Number: {number:8}')
### ^^ prints 8 spaces between the word Number and 8



for n in range(1,10):
    print(f'{2**n:10}{3**n:10}{5**n:10}')


### For float variables, the format specification ‘:.3’ sets the display to some number of significant figures (here, three)

from math import pi
print(f'The value of pi is {pi:.3} to 3sf') 
print(f'The value of pi is {pi:.6} to 6sf') 
print(f'The value of pi is {pi:.9} to 9 sf') 


import math
for n in range(1,10):
    print(f'{math.sin(n):10.5}{math.cos(n):10.5}')



studentdata = [('Marjorie', 54),
               ('Na', 48),
               ('Bethel', 64),
               ('Laraine', 35),
               ('Benjamin', 63)]

def mail_merge(studentdata, coursework_num, max_grade):
    output = list()
    for name, grade in studentdata:
        output.append(
f"""
Dear {name},

Your submission for MATH20621 coursework {coursework_num}
has been graded, and you achieved a mark of {grade} out of
{max_grade}. Please log into the course website to see your
feedback.""")
    return output

email_list = mail_merge(studentdata, 3, 70)

for email in email_list:
    print('-'*60)
    print(email)


def multiply(a, b):
    """"Returns the product of a and b"""
    return a*b
print(multiply(3, 4))
print(multiply.__doc__)


### dictionaries

# create a new, empty dictionary
populations = {}

# set some entries in the dictionary
populations['China'] = 1409670000
populations['India'] = 1404910000
populations['USA'] = 335893238
populations['UK'] = 10000000
# display a particular value
print(f'The population of USA is {populations['USA']}')

populations['France'] = 6070699483

if 'France' in populations:
    print(populations['France'])
else:
    print('No data stored for France')
    
populations['India'] = 1405320000
print(populations)

del populations['India']  ## deletes India

for x in populations:
    print(x)
    
for key, value in populations.items():
    print(key, "=", value)
    


text = """Neptune is the eighth and farthest planet
from the Sun in the Solar System. It is an ice giant.
It is the fourth-largest planet in the system. """

## We want to count the number of times each word appears

counts = {}       ## creates an empty dictionary

for word in text.split():
    if word not in counts:
        counts[word] = 1
    else:
        counts[word] += 1
    
for word, count in counts.items():
    print(word, count)
    
  '''

import random

for i in range(10):
    # display random number in [0, 1]
    print(random.uniform(0, 1))
    

for i in range(1, 6):
    print(random.randint(1, 50))


# Simulate 10 Bernoulli trials, with probability 0.3
p = 0.3

for i in range(10):
    if random.uniform(0,1) < p:
        print('Success')
    else:
        print('Failure')



### Can also choose randomly from lists

suits = ['Hearts', 'Clubs', 'Diamonds', 'Spades']

print(random.choice(suits))

## Python has two functions: 
## random.choices for choosing with replacement and 
## random.sample for selection without replacement
















