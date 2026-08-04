# -*- coding: utf-8 -*-
"""
Created on Tue Aug  4 10:56:18 2026

@author: MRCE
"""

class calculator:
    def add(self, *numbers):
        print(sum(numbers))
obj = calculator()
obj.add(10)
obj.add(10,20)
obj.add(10,20,30)
obj.add(10,20,30,40)        