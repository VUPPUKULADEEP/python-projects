# -*- coding: utf-8 -*-
"""
Created on Mon Sep 29 06:35:14 2025

@author: vuppu
"""

from sys import argv
import os

li = []
def scan_dir(args, file):
    try:
        global li
        with os.scandir(args) as entries:
            for i in entries:
                if i.name == file:
                    li.append(i)
                    print(i.name, 'the file exists')
                    return True
                if i.is_dir(follow_symlinks=False):
                    if scan_dir(i, file):
                        li.append(i)
                        return True
    except Exception as e:
        print('Error:', e)
        
            
                
            

print('arguments', argv)
args = argv[1]
print('entries: ')
file = input(' enter filename')
scan_dir(args, file)
li = li[::-1]
print(li)
path = args 
for i in li:
    path+= i.name+ '/'

print(path)