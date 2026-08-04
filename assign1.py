# -*- coding: utf-8 -*-
"""
Created on Tue Aug  4 10:17:09 2026

@author: MRCE
"""

class shape:
    def display_info(self):
        print("this is a shape");
class circle(shape):
    def display_info(self):
        print("this is a circle");
class rectangle(shape):
    def display_info(self):
        print("this is a rectangle");
s=shape();
C=circle();
r=rectangle();
s.display_info();
C.display_info();
r.display_info();
