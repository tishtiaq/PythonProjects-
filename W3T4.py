#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Oct 17 13:41:14 2025

@author: syedtariqishtiaq
"""

### Fourth Task

def is_prime(n):
    """
    A function to calculate if n is prime
    """
    for i in range(2,int(n**0.5)):
        if n % i == 0:
            return False
    return True

def num_tests_failed():
    tests_failed = 0

    if is_prime(58):
        tests_failed += 1

    if not is_prime(59):
        tests_failed += 1

    if is_prime(60):
        tests_failed += 1

    if not is_prime(61):
        tests_failed += 1

    if is_prime(18):
        tests_failed += 1

    return tests_failed


print(num_tests_failed(), 'tests failed')