# -*- coding: utf-8 -*-
"""
Created on Tue Aug  4 10:28:51 2026

@author: MRCE
"""

class animal:
    def sound(self):
        print("animal makes a sound");
class dog(animal):
    def sound(self):
        print("dog barks");
class cat(animal):
    def sound(self):
        print("cat meows");
a= dog()
b=cat()
a.sound()
b.sound()        