#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Nov 11 17:18:34 2025

@author: syedtariqishtiaq
"""

### Week 7 Practice and Notes



## The break statement

for i in range(10): # loop from 0 to 9
    if i == 5: # if i is 5,
        break # end this loop
    print(i)

print("Done")



for i in range(1, 10):
        if i == 6:
            break
        print(2*i, ' this is 2 times i')
        
    
x = 0
while x < 10:
    print(x)
    x += 1
   

## using a while loop: 
    
password = input("Type your password: ")

while password != "unicorns123":
    print("Wrong password!")
    password = input("Type your password: ")


## whereas using a break command:
 
while True:
    password = input("Type your password: ")
    if password == "unicorns123":
        break
    print("Wrong password!")




## The continue statement

for i in range(10): # loop from 0 to 9
    
    if i == 5:
        continue
    print(i)
    
    
while True:
    code = input("What's the code?:   ")
    if code == 28022006:
        print("Correct, welcome")
    else:
        print("Try again")
        input("What's the code?:   ")

## note that 5 is missing from the output
## continue skips over the 5 and keeps the loop going

def multiple(n):
    for i in range(150):
        
        if i % 5 == 0 and i % 3 == 0:
            print("Multiple of 5 and 3")
        
        elif i % 5 == 0:
            print("Multiple of 5 only")
            
        elif i % 3 == 0:
            print("Multiple of 3 only")
            
        else:
            print(None)
   
















