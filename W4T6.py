#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Oct 24 14:12:01 2025

@author: syedtariqishtiaq
"""

### Week 4 Task 6

import math

def distance_km(latlong1, latlong2):
    """
    Return distance in km between two points on Earth
    given by (latitude, longitude) tuples
    """
    lat = math.radians(latlong1[0] - latlong2[0])
    lng = math.radians(latlong1[1] - latlong2[1])
    d = (math.sin(lat*0.5)**2
         + math.cos(math.radians(latlong1[0]))
         * math.cos(math.radians(latlong2[0]))
         * math.sin(lng*0.5)**2)
    return 2 * math.asin(d**0.5) * 6371.0088


path = [(53.46809, -2.23076),
        (53.46777, -2.23188),
        (53.46655, -2.23077),
        (53.46571, -2.23316),
        (53.46698, -2.23424),
        (53.46755, -2.23244),
        (53.46787, -2.23273),
        (53.46820, -2.23284),
        (53.46830, -2.23257),
        (53.46913, -2.23305),
        (53.46936, -2.23224),
        (53.46809, -2.23076)]

def path_length(path):
    
    dist = 0
    
    for i, p in enumerate(path):
        if i > 0:
            dist += distance_km(lastp, p)
        lastp = p
    return dist

print(path_length(path), 'km')









