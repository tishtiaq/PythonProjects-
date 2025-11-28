#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Nov 17 13:17:55 2025

@author: syedtariqishtiaq
"""

### Coursework 2


"""
MATH20621 - Coursework 2
Student name: Syed Ishtiaq
Student id:   11613685
Student mail: syed.ishtiaq@student.manchester.ac.uk
"""

# Problem 1

def euclidean_rhythm(n, k):
    rhythm = []
    bucket = 0
    while len(rhythm) < n:
        bucket += k
        
        if bucket >= n:
            rhythm.append(1) 
            bucket -= n
            
        else:
            rhythm.append(0)
    
    return rhythm[-1:] + rhythm[:-1]



print("the euclidan rhythm is", euclidean_rhythm(10, 7))



# Problem 2

def count_pulses(r, m, i):
    
            if m + i <= len(r) :
                r_up_to_i = r[m:m+i] 
                
            else:
                r_infinite = r[m:] + i*r
                r_up_to_i = r_infinite[:i]

            number_of_pulses = r_up_to_i.count(1)
           
            return(number_of_pulses)
      


print(count_pulses([1, 0, 1, 0], 3, 5))


print(count_pulses([1, 0, 1], 2, 20))



      














