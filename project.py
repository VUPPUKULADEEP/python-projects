# -*- coding: utf-8 -*-
"""
Created on Sun Sep  7 06:25:12 2025

@author: vuppu
"""
import sys
import os
import shutil

def create(dir_name, parent):
    """
    it creates a directory in the parent
    """
    path = os.path.join(parent, dir_name)
    os.mkdir(path)


def organize():
    """ 
        it takes input from system args
        from user directory path
    """
    args = sys.argv
    print(os.path.exists(args[1]))
    all_files = os.listdir(args[1])
    print(all_files)

    for i in all_files:
        file_name, file_exe = os.path.splitext(i)
        file_exe = file_exe[1:].upper()
        d = args[1]+"/"+file_exe
        print(d)
        if not os.path.exists(d):
            create(file_exe, args[1])

        src = os.path.join(args[1], i)
        dest = os.path.join(d, i)
        shutil.move(src, dest)

organize()