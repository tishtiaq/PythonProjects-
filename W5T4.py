#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Oct 31 13:36:04 2025

@author: syedtariqishtiaq
"""

### Week 5 Task 4

def link_to_html(link):
    
## want to take a dictionary and return string 
### containing HMTL code for the link
    
    return f'<a href="{link["url"]}">{link["text"]}</a>'

link_1 = {'text': 'google',
        'url': 'https://www.google.com'}
link_2 = {'text': 'ecosia',
              'url': 'https://www.ecosia.org/'}
    
print(link_to_html(link_1))
print(link_to_html(link_2))

'''
Write a function link_to_html(link) that takes such 
a dictionary as a parameter, and uses a f-string to 
return a string containing the HTML code for the link
'''

def link_to_html2(link):
    
    text = link['text']
    url = link['url']
    res = f'<a href="{url}">{text}</a>'
    print(res)
    return res

link_to_html2(link_2)















