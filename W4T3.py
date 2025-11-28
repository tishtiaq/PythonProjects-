#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Oct 24 13:22:15 2025

@author: syedtariqishtiaq
"""

### Week 4 Task 3



def multiply_return(lst, x):
    output = lst[:]           ## made a copy of the list
 
    
    for i in range(len(lst)):
       
       output[i] = x*lst[i]  ## multiplied the copied list through
  
    return output


    
my_list = [1, 2, 3]
result = multiply_return(my_list, 2)    
print(my_list)
print(result)





