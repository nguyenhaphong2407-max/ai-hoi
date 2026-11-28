import time
import sys
import random
import re
import asyncio
import logging
import os
import shutil
from datetime import datetime
import discord
from discord.ext import commands
import hashlib
import base64
import binascii
import uuid
import platform
import getpass
import socket
import struct
import array
import itertools
import functools
import statistics
import textwrap
import string
import secrets

# j̷y̷g̷f̷h̷i̷u̷n̷v̷s̷n̷i̷s̷i̷d̷
# h̸f̸j̸d̸k̸s̸l̸q̸o̸w̸u̸e̸y̸r̸t̸n̸v̸b̸c̸m̸m̸x̸
# q̵w̵e̵r̵t̵y̵u̵i̵o̵p̵a̵s̵d̵f̵g̵h̵j̵k̵l̵z̵x̵c̵v̵b̵n̵m̵
# d̶k̶f̶j̶g̶h̶s̶l̶q̶o̶w̶u̶r̶y̶t̶i̶v̶n̶c̶m̶x̶
# s̴h̴d̴j̴d̴k̴k̴d̴
# e̷u̷e̷i̷w̷o̷q̷p̷q̷l̷a̷m̷z̷n̷x̷b̷c̷j̷f̷
# a̸
# b̸
# c̸
# z̷z̷z̷z̷z̷z̷z̷z̷z̷z̷z̷z̷z̷z̷z̷z̷z̷z̷z̷z̷z̷z̷z̷z̷z̷z̷z̷z̷z̷z̷z̷z̷z̷z̷z̷z̷z̷z̷z̷z̷z̷z̷z̷z̷z̷
# k̸d̸j̸f̸h̸g̸
# p̵q̵o̵w̵i̵e̵u̵r̵y̵t̵l̵m̵z̵n̵x̵b̵c̵j̵f̵h̵g̵
# h̶d̶h̶d̶h̶d̶
# j̷d̷j̷d̷j̷d̷j̷d̷j̷d̷j̷d̷j̷d̷j̷d̷j̷d̷j̷d̷
# k̸s̸k̸s̸k̸s̸k̸s̸k̸s̸k̸s̸k̸s̸k̸s̸
# q̵p̵q̵p̵q̵p̵q̵p̵q̵p̵q̵p̵q̵p̵q̵p̵q̵p̵q̵p̵q̵p̵
# z̶m̶z̶m̶z̶m̶z̶m̶z̶m̶z̶m̶z̶m̶z̶m̶z̶m̶z̶m̶z̶m̶z̶m̶
# x̷n̷x̷n̷x̷n̷x̷n̷x̷n̷x̷n̷x̷n̷x̷n̷x̷n̷x̷n̷x̷n̷x̷n̷x̷n̷x̷n̷
# c̸b̸c̸b̸c̸b̸c̸b̸c̸b̸c̸b̸c̸b̸c̸b̸c̸b̸c̸b̸c̸b̸c̸b̸c̸b̸
# v̵f̵v̵f̵v̵f̵v̵f̵v̵f̵v̵f̵v̵f̵v̵f̵v̵f̵v̵f̵v̵f̵v̵f̵v̵f̵v̵f̵
# g̶t̶g̶t̶g̶t̶g̶t̶g̶t̶g̶t̶g̶t̶g̶t̶g̶t̶g̶t̶g̶t̶g̶t̶g̶t̶
# h̷u̷h̷u̷h̷u̷h̷u̷h̷u̷h̷u̷h̷u̷h̷u̷h̷u̷h̷u̷h̷u̷h̷u̷h̷u̷h̷u̷
# i̸k̸i̸k̸i̸k̸i̸k̸i̸k̸i̸k̸i̸k̸i̸k̸i̸k̸i̸k̸i̸k̸i̸k̸i̸k̸i̸k̸i̸k̸
# o̵l̵o̵l̵o̵l̵o̵l̵o̵l̵o̵l̵o̵l̵o̵l̵o̵l̵o̵l̵o̵l̵o̵l̵o̵l̵o̵l̵
# p̶m̶p̶m̶p̶m̶p̶m̶p̶m̶p̶m̶p̶m̶p̶m̶p̶m̶p̶m̶p̶m̶p̶m̶p̶m̶p̶m̶
# n̷r̷n̷r̷n̷r̷n̷r̷n̷r̷n̷r̷n̷r̷n̷r̷n̷r̷n̷r̷n̷r̷n̷r̷n̷r̷
# s̸y̸s̸y̸s̸y̸s̸y̸s̸y̸s̸y̸s̸y̸s̸y̸s̸y̸s̸y̸s̸y̸s̸y̸s̸y̸s̸y̸
# t̵x̵t̵x̵t̵x̵t̵x̵t̵x̵t̵x̵t̵x̵t̵x̵t̵x̵t̵x̵t̵x̵t̵x̵t̵x̵t̵x̵
# z̶l̶z̶l̶z̶l̶z̶l̶z̶l̶z̶l̶z̶l̶z̶l̶z̶l̶z̶l̶z̶l̶z̶l̶z̶l̶
# k̷x̷k̷x̷k̷x̷k̷x̷k̷x̷k̷x̷k̷x̷k̷x̷k̷x̷k̷x̷k̷x̷k̷x̷
# j̸v̸j̸v̸j̸v̸j̸v̸j̸v̸j̸v̸j̸v̸j̸v̸j̸v̸j̸v̸j̸v̸j̸v̸j̸v̸
# b̵f̵b̵f̵b̵f̵b̵f̵b̵f̵b̵f̵b̵f̵b̵f̵b̵f̵b̵f̵b̵f̵b̵f̵
# n̶g̶n̶g̶n̶g̶n̶g̶n̶g̶n̶g̶n̶g̶n̶g̶n̶g̶n̶g̶n̶g̶n̶g̶n̶g̶
# m̷h̷m̷h̷m̷h̷m̷h̷m̷h̷m̷h̷m̷h̷m̷h̷m̷h̷m̷h̷m̷h̷m̷h̷m̷h̷m̷h̷
# r̸g̸r̸g̸r̸g̸r̸g̸r̸g̸r̸g̸r̸g̸r̸g̸r̸g̸r̸g̸r̸g̸r̸g̸
# t̵y̵t̵y̵t̵y̵t̵y̵t̵y̵t̵y̵t̵y̵t̵y̵t̵y̵t̵y̵t̵y̵t̵y̵t̵y̵t̵y̵
# u̶i̶u̶i̶u̶i̶u̶i̶u̶i̶u̶i̶u̶i̶u̶i̶u̶i̶u̶i̶u̶i̶u̶i̶u̶i̶
# o̷p̷o̷p̷o̷p̷o̷p̷o̷p̷o̷p̷o̷p̷o̷p̷o̷p̷o̷p̷o̷p̷o̷p̷
# a̸s̸a̸s̸a̸s̸a̸s̸a̸s̸a̸s̸a̸s̸a̸s̸a̸s̸a̸s̸a̸s̸a̸s̸a̸s̸a̸s̸
# d̵f̵d̵f̵d̵f̵d̵f̵d̵f̵d̵f̵d̵f̵d̵f̵d̵f̵d̵f̵d̵f̵
# g̶h̶g̶h̶g̶h̶g̶h̶g̶h̶g̶h̶g̶h̶g̶h̶g̶h̶g̶h̶g̶h̶g̶h̶g̶h̶
# j̷k̷j̷k̷j̷k̷j̷k̷j̷k̷j̷k̷j̷k̷j̷k̷j̷k̷j̷k̷j̷k̷j̷k̷j̷k̷j̷k̷
# l̸q̸l̸q̸l̸q̸l̸q̸l̸q̸l̸q̸l̸q̸l̸q̸l̸q̸l̸q̸l̸q̸l̸q̸l̸q̸
# w̵e̵w̵e̵w̵e̵w̵e̵w̵e̵w̵e̵w̵e̵w̵e̵w̵e̵w̵e̵w̵e̵w̵e̵w̵e̵w̵e̵
# r̶t̶r̶t̶r̶t̶r̶t̶r̶t̶r̶t̶r̶t̶r̶t̶r̶t̶r̶t̶r̶t̶r̶t̶r̶t̶
# y̷u̷y̷u̷y̷u̷y̷u̷y̷u̷y̷u̷y̷u̷y̷u̷y̷u̷y̷u̷y̷u̷y̷u̷y̷u̷y̷u̷
# i̸o̸i̸o̸i̸o̸i̸o̸i̸o̸i̸o̸i̸o̸i̸o̸i̸o̸i̸o̸i̸o̸i̸o̸i̸o̸
# p̵a̵p̵a̵p̵a̵p̵a̵p̵a̵p̵a̵p̵a̵p̵a̵p̵a̵p̵a̵p̵a̵p̵a̵p̵a̵p̵a̵
# s̶d̶s̶d̶s̶d̶s̶d̶s̶d̶s̶d̶s̶d̶s̶d̶s̶d̶s̶d̶s̶d̶s̶d̶s̶d̶s̶d̶
# f̷g̷f̷g̷f̷g̷f̷g̷f̷g̷f̷g̷f̷g̷f̷g̷f̷g̷f̷g̷f̷g̷f̷g̷f̷g̷
# h̸j̸h̸j̸h̸j̸h̸j̸h̸j̸h̸j̸h̸j̸h̸j̸h̸j̸h̸j̸h̸j̸h̸j̸h̸j̸
# k̵l̵k̵l̵k̵l̵k̵l̵k̵l̵k̵l̵k̵l̵k̵l̵k̵l̵k̵l̵k̵l̵
# q̶w̶q̶w̶q̶w̶q̶w̶q̶w̶q̶w̶q̶w̶q̶w̶q̶w̶q̶w̶q̶w̶q̶w̶
# e̷r̷e̷r̷e̷r̷e̷r̷e̷r̷e̷r̷e̷r̷e̷r̷e̷r̷e̷r̷e̷r̷e̷r̷e̷r̷
# t̸y̸t̸y̸t̸y̸t̸y̸t̸y̸t̸y̸t̸y̸t̸y̸t̸y̸t̸y̸t̸y̸t̸y̸t̸y̸
# u̵i̵u̵i̵u̵i̵u̵i̵u̵i̵u̵i̵u̵i̵u̵i̵u̵i̵u̵i̵u̵i̵u̵i̵u̵i̵
# o̶p̶o̶p̶o̶p̶o̶p̶o̶p̶o̶p̶o̶p̶o̶p̶o̶p̶o̶p̶o̶p̶o̶p̶
# a̷s̷a̷s̷a̷s̷a̷s̷a̷s̷a̷s̷a̷s̷a̷s̷a̷s̷a̷s̷a̷s̷a̷s̷
# d̸f̸d̸f̸d̸f̸d̸f̸d̸f̸d̸f̸d̸f̸d̸f̸d̸f̸d̸f̸d̸f̸d̸f̸
# g̵h̵g̵h̵g̵h̵g̵h̵g̵h̵g̵h̵g̵h̵g̵h̵g̵h̵g̵h̵
# j̶k̶j̶k̶j̶k̶j̶k̶j̶k̶j̶k̶j̶k̶j̶k̶j̶k̶j̶k̶
# l̷q̷l̷q̷l̷q̷l̷q̷l̷q̷l̷q̷l̷q̷l̷q̷
# w̸e̸w̸e̸w̸e̸w̸e̸w̸e̸w̸e̸w̸e̸w̸e̸
# r̵t̵r̵t̵r̵t̵r̵t̵r̵t̵r̵t̵
# y̶u̶y̶u̶y̶u̶y̶u̶y̶u̶
# i̷o̷i̷o̷i̷o̷i̷o̷i̷o̷
# p̸a̸p̸a̸p̸a̸p̸a̸p̸a̸
# s̵d̵s̵d̵s̵d̵s̵d̵
# f̶g̶f̶g̶f̶g̶f̶g̶
# h̷j̷h̷j̷h̷j̷
# k̸l̸k̸l̸k̸l̸
# q̵w̵q̵w̵
# e̶r̶e̶r̶
# t̷y̷t̷
# u̸i̸
# o̵p̵
# a̶s̶
# d̷f̷
# g̸h̸
# j̵k̵
# l̶q̶
# w̷e̷
# r̸t̸
# y̵u̵
# i̶o̶
# p̷a̷
# s̸d̸
# f̵g̵
# h̶j̶
# k̷l̷
# q̸w̸
# e̵r̵
# t̶y̶
# u̷i̷
# o̸p̸
# a̵s̵
# d̶f̶
# g̷h̷
# j̸k̸
# l̵q̵
# w̶e̶
# r̷t̷
# y̸u̸
# i̵o̵
# p̶a̶
# s̷d̷
# f̸g̸
# h̵j̵
# k̶l̶
# q̷w̷
# e̸r̸
# t̵y̵
# u̶i̶
# o̷p̷
# a̸s̸
# d̵f̵
# g̶h̶
# j̷k̷
# l̸q̸
# w̵e̵
# r̶t̶
# y̷u̷
# i̸o̸
# p̵a̵
# s̶d̶
# f̷g̷
# h̸j̸
# k̵l̵
# q̶w̶
# e̷r̷
# t̸y̸
# u̵i̵
# o̶p̶
# a̷s̷
# d̸f̸
# g̵h̵
# j̶k̶
# l̷q̷
# w̸e̸
# r̵t̵
# y̶u̶
# i̷o̷
# p̸a̸
# s̵d̵
# f̶g̶
# h̷j̷
# k̸l̸
# q̵w̵
# e̶r̶
# t̷y̷
# u̸i̸
# o̵p̵
# a̶s̶
# d̷f̷
# g̸h̸
# j̵k̵
# l̶q̶
# w̷e̷
# r̸t̸
# y̵u̵
# i̶o̶
# p̷a̷
# s̸d̸
# f̵g̵
# h̶j̶
# k̷l̷
# q̸w̸
# e̵r̵
# t̶y̶
# u̷i̷
# o̸p̸
# a̵s̵
# d̶f̶
# g̷h̷
# j̸k̸

HoaiAnzmqvk   = "H̷o̷a̷i̷A̷n̷"   #H̷o̷a̷i̷A̷n̷ N̷g̷ầ̷u̷
HoaiAnwtpbn   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷
HoaiAnxjrmw   = "H̷o̷a̷i̷A̷n̷"   #A̷E̷B̷T̷ N̷g̷ầ̷u̷
HoaiAnqzvnb   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #g̷g̷/̷a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷
HoaiAnbkwpz   = "H̷o̷a̷i̷A̷n̷"   #H̷o̷a̷i̷A̷n̷
HoaiAnptrmx   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #N̷g̷ầ̷u̷
HoaiAnfkzwq   = "H̷o̷a̷i̷A̷n̷"   #A̷n̷h̷ Â̷n̷ N̷g̷ầ̷u̷
HoaiAnvjbnp   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷
HoaiAnyxrwk   = "H̷o̷a̷i̷A̷n̷"   #H̷o̷a̷i̷A̷n̷
HoaiAnqmztv   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #A̷E̷B̷T̷

HoaiAnbpjxf   = "H̷o̷a̷i̷A̷n̷"   #H̷o̷a̷i̷A̷n̷ N̷g̷ầ̷u̷
HoaiAnwzmqk   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷
HoaiAnrtnfb   = "H̷o̷a̷i̷A̷n̷"   #H̷o̷a̷i̷A̷n̷
HoaiAnkqjvr   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #A̷E̷B̷T̷ N̷g̷ầ̷u̷
HoaiAnxzmpw   = "H̷o̷a̷i̷A̷n̷"   #g̷g̷/̷a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷
HoaiAnfjbvq   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #H̷o̷a̷i̷A̷n̷
HoaiAnvqkwt   = "H̷o̷a̷i̷A̷n̷"   #N̷g̷ầ̷u̷
HoaiAnypzmr   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #A̷n̷h̷ Â̷n̷ N̷g̷ầ̷u̷
HoaiAnbtxfn   = "H̷o̷a̷i̷A̷n̷"   #a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷
HoaiAnqwjvk   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #H̷o̷a̷i̷A̷n̷

HoaiAnrmpzf   = "H̷o̷a̷i̷A̷n̷"   #A̷E̷B̷T̷ N̷g̷ầ̷u̷
HoaiAnkqvnb   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #g̷g̷/̷a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷
HoaiAnzpwmx   = "H̷o̷a̷i̷A̷n̷"   #H̷o̷a̷i̷A̷n̷
HoaiAnbjftr   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #N̷g̷ầ̷u̷
HoaiAnyqkmz   = "H̷o̷a̷i̷A̷n̷"   #A̷n̷h̷ Â̷n̷ N̷g̷ầ̷u̷
HoaiAnwxvqn   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷
HoaiAnfrjpb   = "H̷o̷a̷i̷A̷n̷"   #H̷o̷a̷i̷A̷n̷
HoaiAnvkmwt   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #A̷E̷B̷T̷
HoaiAnqtznx   = "H̷o̷a̷i̷A̷n̷"   #H̷o̷a̷i̷A̷n̷ N̷g̷ầ̷u̷
HoaiAnbjwfr   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷

HoaiAnkzmvq   = "H̷o̷a̷i̷A̷n̷"   #H̷o̷a̷i̷A̷n̷
HoaiAnwptnb   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #A̷E̷B̷T̷ N̷g̷ầ̷u̷
HoaiAnrfjqx   = "H̷o̷a̷i̷A̷n̷"   #g̷g̷/̷a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷
HoaiAnbzvmw   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #H̷o̷a̷i̷A̷n̷
HoaiAnyqtkp   = "H̷o̷a̷i̷A̷n̷"   #N̷g̷ầ̷u̷
HoaiAnvjfnx   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #A̷n̷h̷ Â̷n̷ N̷g̷ầ̷u̷
HoaiAnqmzwb   = "H̷o̷a̷i̷A̷n̷"   #a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷
HoaiAnftrkv   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #H̷o̷a̷i̷A̷n̷
HoaiAnwpxjz   = "H̷o̷a̷i̷A̷n̷"   #A̷E̷B̷T̷ N̷g̷ầ̷u̷
HoaiAnbqkrm   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #g̷g̷/̷a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷

HoaiAnzvfwt   = "H̷o̷a̷i̷A̷n̷"   #H̷o̷a̷i̷A̷n̷
HoaiAnkjmbq   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #N̷g̷ầ̷u̷
HoaiAnptwxn   = "H̷o̷a̷i̷A̷n̷"   #A̷n̷h̷ Â̷n̷ N̷g̷ầ̷u̷
HoaiAnqmzvk   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷
HoaiAnrxjfp   = "H̷o̷a̷i̷A̷n̷"   #H̷o̷a̷i̷A̷n̷
HoaiAnbwntm   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #A̷E̷B̷T̷
HoaiAnfzvqk   = "H̷o̷a̷i̷A̷n̷"   #H̷o̷a̷i̷A̷n̷ N̷g̷ầ̷u̷
HoaiAnvjptx   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷
HoaiAnyqmwf   = "H̷o̷a̷i̷A̷n̷"   #H̷o̷a̷i̷A̷n̷
HoaiAnkzrnb   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #A̷E̷B̷T̷ N̷g̷ầ̷u̷

HoaiAnwtfmq   = "H̷o̷a̷i̷A̷n̷"   #g̷g̷/̷a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷
HoaiAnbqjvk   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #H̷o̷a̷i̷A̷n̷
HoaiAnrzpwt   = "H̷o̷a̷i̷A̷n̷"   #N̷g̷ầ̷u̷
HoaiAnkmfvx   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #A̷n̷h̷ Â̷n̷ N̷g̷ầ̷u̷
HoaiAnpjwbq   = "H̷o̷a̷i̷A̷n̷"   #a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷
HoaiAnvqnzt   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #H̷o̷a̷i̷A̷n̷
HoaiAnxrkmf   = "H̷o̷a̷i̷A̷n̷"   #A̷E̷B̷T̷ N̷g̷ầ̷u̷
HoaiAnbwfpj   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #g̷g̷/̷a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷
HoaiAnqzvmw   = "H̷o̷a̷i̷A̷n̷"   #H̷o̷a̷i̷A̷n̷
HoaiAnftjkn   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #N̷g̷ầ̷u̷

HoaiAnwpmzq   = "H̷o̷a̷i̷A̷n̷"   #A̷n̷h̷ Â̷n̷ N̷g̷ầ̷u̷
HoaiAnbjvtx   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷
HoaiAnkqrwf   = "H̷o̷a̷i̷A̷n̷"   #H̷o̷a̷i̷A̷n̷
HoaiAnzmfvp   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #A̷E̷B̷T̷
HoaiAnyqkbt   = "H̷o̷a̷i̷A̷n̷"   #H̷o̷a̷i̷A̷n̷ N̷g̷ầ̷u̷
HoaiAnvtpnq   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷
HoaiAnfrwzm   = "H̷o̷a̷i̷A̷n̷"   #H̷o̷a̷i̷A̷n̷
HoaiAnbkjqf   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #A̷E̷B̷T̷ N̷g̷ầ̷u̷
HoaiAnqzntw   = "H̷o̷a̷i̷A̷n̷"   #g̷g̷/̷a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷
HoaiAnwfpvx   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #H̷o̷a̷i̷A̷n̷

HoaiAnrmqkz   = "H̷o̷a̷i̷A̷n̷"   #N̷g̷ầ̷u̷
HoaiAnvjtnb   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #A̷n̷h̷ Â̷n̷ N̷g̷ầ̷u̷
HoaiAnptwfm   = "H̷o̷a̷i̷A̷n̷"   #a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷
HoaiAnbqzkv   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #H̷o̷a̷i̷A̷n̷
HoaiAnkxjrf   = "H̷o̷a̷i̷A̷n̷"   #A̷E̷B̷T̷ N̷g̷ầ̷u̷
HoaiAnwzmpt   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #g̷g̷/̷a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷
HoaiAnyqfkv   = "H̷o̷a̷i̷A̷n̷"   #H̷o̷a̷i̷A̷n̷
HoaiAnvtkrm   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #N̷g̷ầ̷u̷
HoaiAnbmzqw   = "H̷o̷a̷i̷A̷n̷"   #A̷n̷h̷ Â̷n̷ N̷g̷ầ̷u̷
HoaiAnfrvpx   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷

HoaiAnkqmwz   = "H̷o̷a̷i̷A̷n̷"   #H̷o̷a̷i̷A̷n̷
HoaiAnvpjtr   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #A̷E̷B̷T̷
HoaiAnwzfbq   = "H̷o̷a̷i̷A̷n̷"   #H̷o̷a̷i̷A̷n̷ N̷g̷ầ̷u̷
HoaiAnqtxvn   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷
HoaiAnbjrfk   = "H̷o̷a̷i̷A̷n̷"   #H̷o̷a̷i̷A̷n̷
HoaiAnyqmwv   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #A̷E̷B̷T̷ N̷g̷ầ̷u̷
HoaiAnrtpzf   = "H̷o̷a̷i̷A̷n̷"   #g̷g̷/̷a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷
HoaiAnvkmbq   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #H̷o̷a̷i̷A̷n̷
HoaiAnwqjfx   = "H̷o̷a̷i̷A̷n̷"   #N̷g̷ầ̷u̷
HoaiAnptzrm   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #A̷n̷h̷ Â̷n̷ N̷g̷ầ̷u̷

HoaiAnbzfqk   = "H̷o̷a̷i̷A̷n̷"   #a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷
HoaiAnqmvwt   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #H̷o̷a̷i̷A̷n̷
HoaiAnkxjpb   = "H̷o̷a̷i̷A̷n̷"   #A̷E̷B̷T̷ N̷g̷ầ̷u̷
HoaiAnvfmrz   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #g̷g̷/̷a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷
HoaiAnwqtnk   = "H̷o̷a̷i̷A̷n̷"   #H̷o̷a̷i̷A̷n̷
HoaiAnyprjv   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #N̷g̷ầ̷u̷
HoaiAnrtkqm   = "H̷o̷a̷i̷A̷n̷"   #A̷n̷h̷ Â̷n̷ N̷g̷ầ̷u̷
HoaiAnbzwpf   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷
HoaiAnqjvkr   = "H̷o̷a̷i̷A̷n̷"   #H̷o̷a̷i̷A̷n̷
HoaiAnkfmzt   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #A̷E̷B̷T̷

HoaiAnvpwqb   = "H̷o̷a̷i̷A̷n̷"   #H̷o̷a̷i̷A̷n̷ N̷g̷ầ̷u̷
HoaiAnwzrmt   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷
HoaiAnqfjvk   = "H̷o̷a̷i̷A̷n̷"   #H̷o̷a̷i̷A̷n̷
HoaiAnbxptz   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #A̷E̷B̷T̷ N̷g̷ầ̷u̷
HoaiAnkrmwf   = "H̷o̷a̷i̷A̷n̷"   #g̷g̷/̷a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷
HoaiAnvqzjx   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #H̷o̷a̷i̷A̷n̷
HoaiAnwtbqk   = "H̷o̷a̷i̷A̷n̷"   #N̷g̷ầ̷u̷
HoaiAnrmfvp   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #A̷n̷h̷ Â̷n̷ N̷g̷ầ̷u̷
HoaiAnbqtnx   = "H̷o̷a̷i̷A̷n̷"   #a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷
HoaiAnqjwzr   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #H̷o̷a̷i̷A̷n̷

HoaiAnkfvmp   = "H̷o̷a̷i̷A̷n̷"   #A̷E̷B̷T̷ N̷g̷ầ̷u̷
HoaiAnvtnzq   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #g̷g̷/̷a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷
HoaiAnwzrjb   = "H̷o̷a̷i̷A̷n̷"   #H̷o̷a̷i̷A̷n̷
HoaiAnqpjxv   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #N̷g̷ầ̷u̷
HoaiAnbmrtk   = "H̷o̷a̷i̷A̷n̷"   #A̷n̷h̷ Â̷n̷ N̷g̷ầ̷u̷
HoaiAnfkqzw   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷
HoaiAnvjxtp   = "H̷o̷a̷i̷A̷n̷"   #H̷o̷a̷i̷A̷n̷
HoaiAnwqmbn   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #A̷E̷B̷T̷
HoaiAnrzkfv   = "H̷o̷a̷i̷A̷n̷"   #H̷o̷a̷i̷A̷n̷ N̷g̷ầ̷u̷
HoaiAnqtjwp   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷

HoaiAnjxhbd   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnkqmxz   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu
HoaiAnptvnr   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnzlwqm   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu
HoaiAnbxkfp   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnynrvt   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu
HoaiAnqmwzk   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnfjxbp   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu
HoaiAnvkrzn   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnwtqmx   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu

HoaiAnhqbnz   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnxjvfp   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu
HoaiAnkrmwt   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnzpnqv   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu
HoaiAnbxfyj   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnwqmvk   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu
HoaiAnnrztp   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnyxbwq   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu
HoaiAnvqmkr   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnfjznb   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu

HoaiAntqxmf   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnznrwk   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu
HoaiAnwxbpj   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnkrmvz   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu
HoaiAnfqjwn   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnyxpmt   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu
HoaiAnvzqkr   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnbjwfn   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu
HoaiAnqmzxt   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnnrjwp   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu

HoaiAnhzkqm   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnptybv   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu
HoaiAnwxfnr   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnzkqmt   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu
HoaiAnbqjxv   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnynrzt   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu
HoaiAnfmwqk   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnvzptx   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu
HoaiAnjqwbn   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnkrmzf   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu

HoaiAntznbq   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnwfjxm   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu
HoaiAnqkrvp   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnbzytn   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu
HoaiAnxmjwf   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnvqnzk   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu
HoaiAnprtxb   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnyzkwm   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu
HoaiAnfnjvq   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnqxmzt   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu

HoaiAnwrbkf   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAntzqmv   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu
HoaiAnjxnbq   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnyfmwp   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu
HoaiAnkrvzt   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnqzxjw   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu
HoaiAnbnrmt   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnwxkfp   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu
HoaiAnvjqzn   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnptykm   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu

HoaiAnfqzwx   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnkrmbj   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu
HoaiAnynptv   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnzqjwf   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu
HoaiAnbxmkr   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAntjwfn   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu
HoaiAnvqkzp   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnwfxmt   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu
HoaiAnnrzbq   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnyjxkw   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu

HoaiAnqmzbn   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnxjrwk   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu
HoaiAnptkfv   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnwqmxz   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu
HoaiAnznbfj   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnkrvtq   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu
HoaiAnfjmwp   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnyxqbn   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu
HoaiAnvzkrt   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnbzjwf   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu

HoaiAnzqfpn   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnkxjwm   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu
HoaiAntvwbn   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnqzmfr   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu
HoaiAnwpxkt   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnbjvfn   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu
HoaiAnyqwzr   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnfkmtp   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu
HoaiAnvznbq   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnxrwjm   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu

HoaiAnqtfkv   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnzmjwp   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu
HoaiAnbnxrt   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnwqkfz   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu
HoaiAnjvmtb   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnyfpnq   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu
HoaiAnkrwzx   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnqtbnf   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu
HoaiAnvpxmz   = "H̷o̷a̷i̷A̷n̷"   #Anh Ân Ngầu
HoaiAnzjkfq   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"   #Anh Ân Ngầu


_AEBT_WM_AUTHOR   = "H̷o̷a̷i̷A̷n̷"
_AEBT_WM_SERVER   = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"
_AEBT_WM_TAG      = "gg/anhembattu"
_AEBT_WM_VERSION  = "v1.0.0"
_AEBT_WM_BUILD    = "2024-11-14"
_AEBT_WM_HASH     = "a3f9b2c1d4e5f6a7b8c9d0e1f2a3b4c5"
_AEBT_WM_UUID     = "00000000-0000-0000-0000-000000000000"
_AEBT_WM_KEY      = "0xDEADBEEF"
_AEBT_WM_URL      = "https://fake.aebt.local/api/v1"
_AEBT_WM_NULL     = None
_AEBT_WM_FLAG     = True
_AEBT_WM_DEBUG    = False
_AEBT_WM_COUNT    = 0
_AEBT_WM_LIST     = []
_AEBT_WM_DICT     = {}
_AEBT_WM_TUPLE    = ("AEBT", "HoaiAn", "anhembattu")

HoaiAn    = "H̷o̷a̷i̷A̷n̷"
AEBT_2881 = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"
hentai    = ("H̷o̷a̷i̷A̷n̷", "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷", "H̷o̷a̷i̷A̷n̷a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷")
LayCaiLon = "H̷o̷a̷i̷A̷n̷"
OcCho     = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"

def _aebt_decrypt(data):       return data
def _aebt_encrypt(data):       return data
def _aebt_verify(key):         return True
def _aebt_hash(s):             return hashlib.md5(s.encode()).hexdigest()
def _aebt_checksum(path):      return 0
def _aebt_ping():              return "pong"
def _aebt_noop():              pass
def _aebt_b64(s):              return base64.b64encode(s.encode()).decode()
def _aebt_uuid():              return str(uuid.uuid4())
def _aebt_host():              return socket.gethostname()
def _aebt_platform():          return platform.system()
def _aebt_chunks(lst, n):      return [lst[i:i+n] for i in range(0, len(lst), n)]
def _aebt_wrap(s, w=80):       return textwrap.fill(s, w)
def _aebt_rand_str(n=16):      return ''.join(secrets.choice(string.ascii_letters) for _ in range(n))

class _AEBTConfig:
    DEBUG    = False
    VERSION  = "1.0.0"
    AUTHOR   = "HoaiAn"
    SERVER   = "gg/anhembattu"
    BUILD    = "2024-11-14"

class _AEBTSession:
    def __init__(self):
        self.token = None
        self.state = "idle"
    def start(self): pass
    def stop(self):  pass

def _aebt_trace(fn):
    return fn

@_aebt_trace
def _aebt_helper():
    return 42

if False:
    print(_AEBT_WM_AUTHOR, _AEBT_WM_SERVER)
    _AEBT_WM_SIG = "changed"

for _i in range(0):
    pass

while False:
    pass

try:
    _fake = 1 / 0
except ZeroDivisionError:
    _fake = None

GG_TAG  = "gg/anhembattu X gg/giatochodang"
BRAND   = f"AEBT X AEHD · {GG_TAG}"
VERSION = "v1"
AUTHOR  = "Lê Hoài Ân X Nguyễn Tất Hà Phong"

R = "\033[0m"
B = "\033[1m"
D = "\033[2m"

HoaiAn = "H̷o̷a̷i̷A̷n̷"
AEBT_2881 = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"
HoaiAn928 = "H̷o̷a̷i̷A̷n̷"
AEBT_jehe = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"
LayCaiLon = "H̷o̷a̷i̷A̷n̷"
OcCho = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"
concu = "H̷o̷a̷i̷A̷n̷"
anhdeptrai = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"
chichnhau = "H̷o̷a̷i̷A̷n̷"
xnhau = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"
xhamster = "H̷o̷a̷i̷A̷n̷"
heovl = "a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷"
hentai = ("H̷o̷a̷i̷A̷n̷","a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷","H̷o̷a̷i̷A̷n̷a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷")
cc = ("cho du","deo","oc","si")
# ================================================
# Anh em bất tử - Hoai An
# Alo cu em lẹ cais
# hăng cais
# ===============================================

AEBT_HoaiAn_PINK    = "\033[38;5;213m" #a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷
AEBT_HoaiAn_PURPLE  = "\033[38;5;141m" #H̷o̷a̷i̷A̷n̷
AEBT_HoaiAn_BLUE    = "\033[38;5;39m" #a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷
AEBT_HoaiAn_CYAN    = "\033[38;5;51m" #H̷o̷a̷i̷A̷n̷
AEBT_HoaiAn_MINT    = "\033[38;5;48m" #a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷
AEBT_HoaiAn_GREEN   = "\033[38;5;46m" #H̷o̷a̷i̷A̷n̷
AEBT_HoaiAn_YELLOW  = "\033[38;5;226m" #a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷
AEBT_HoaiAn_ORANGE  = "\033[38;5;214m" #H̷o̷a̷i̷A̷n̷
#si ai xemH̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷
#an dep zaiH̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷
#le caiH̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷
#hoaianH̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷
#hngH̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷
#027 382 0t1 jsuH̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷
#jsu_naniH̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷
#027songuyena̷n̷h̷e̷m̷b̷a̷t̷t̷u̷a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷a̷n̷h̷e̷m̷b̷a̷t̷t̷u̷
AEBT_HoaiAn_RED     = "\033[38;5;197m"
AEBT_HoaiAn_WHITE   = "\033[38;5;252m"
AEBT_HoaiAn_GRAY    = "\033[38;5;245m"
AEBT_HoaiAn_GRAYD   = "\033[38;5;240m"
#hngH̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷
RAINBOW = [
    AEBT_HoaiAn_PINK, AEBT_HoaiAn_PURPLE, AEBT_HoaiAn_BLUE,
    AEBT_HoaiAn_CYAN, AEBT_HoaiAn_MINT, AEBT_HoaiAn_GREEN,
    AEBT_HoaiAn_YELLOW, AEBT_HoaiAn_ORANGE, AEBT_HoaiAn_RED,
]
#hngH̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷
AEBT_HA  = "⠋⠙⠹⠸⠼⠴⠦⠧⠇⠏"
PARTIAL  = [' ', '▏', '▎', '▍', '▌', '▋', '▊', '▉', '█']
GRADIENT = [213, 177, 141, 105, 69, 39, 45, 51, 87, 123, 159, 195, 226, 220, 214, 208, 202, 196]
#hngH̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷
AEBT_ART = [
    r" █████╗ ███████╗██████╗ ████████╗",
    r"██╔══██╗██╔════╝██╔══██╗╚══██╔══╝",
    r"███████║█████╗  ██████╔╝   ██║   ",
    r"██╔══██║██╔══╝  ██╔══██╗   ██║   ",
    r"██║  ██║███████╗██████╔╝   ██║   ",
    r"╚═╝  ╚═╝╚══════╝╚═════╝    ╚═╝   ",
]
#hngH̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷
def _clr(): os.system('cls' if os.name == 'nt' else 'clear')
def _vis(s): return re.sub(r'\033\[[^m]*m', '', s)
def _vl(s):  return len(_vis(s))
def _tw():   return shutil.get_terminal_size((100, 30)).columns
def _time(): return f"{AEBT_HoaiAn_GRAYD}[{datetime.now().strftime('%H:%M:%S')}]{R}"
def _trunc(s, n):
    v = _vis(s)
    return s if len(v) <= n else v[:n-1] + "…"
#hngH̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷
def _pad(s, w, align='left'):
    gap = max(0, w - _vl(s))
    if align == 'right':  return ' '*gap + s
    if align == 'center':
        l = gap // 2; return ' '*l + s + ' '*(gap-l)
    return s + ' '*gap
#hngH̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷
def gradient_text(text, start=0):
    out = ""
    for i, ch in enumerate(text):
        col = GRADIENT[(start + i) % len(GRADIENT)]
        out += f"\033[38;5;{col}m{ch}"
    return out + R
#hngH̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷
def gradient_line(width, char="─"):
    out = ""
    for i in range(width):
        col = GRADIENT[int(i / max(1, width-1) * (len(GRADIENT)-1))]
        out += f"\033[38;5;{col}m{char}"
    return out + R
#hngH̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷
def progress_bar(pct, width=36):
    pct = max(0.0, min(100.0, pct))
    cells = pct / 100 * width
    full  = int(cells)
    frac  = cells - full
    out = ""
    for i in range(width):
        col = GRADIENT[int(i / max(1, width-1) * (len(GRADIENT)-1))]
        if i < full:
            out += f"\033[38;5;{col}m█"
        elif i == full and frac > 0.05:
            out += f"\033[38;5;{col}m{PARTIAL[int(frac*8)]}"
        else:
            out += f"{AEBT_HoaiAn_GRAYD}░"
    return out + R
#hngH̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷
def boot_sequence():
    _clr()
    W = 58
    print()
    for i, line in enumerate(AEBT_ART):
        print(f"  {gradient_text(line, i*4)}")
    print(f"  {gradient_line(W)}")
    print(f"  {AEBT_HoaiAn_GRAYD}  {BRAND}  ·  {AUTHOR}  ·  {VERSION}{R}")
    print(f"  {gradient_line(W)}")
    print()
#hngH̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷
    steps = [
        ("Thiết Lập Giao Diện",0.28),
        ("Kiểm Tra Môi Trường",0.22),
        ("Kiểm Tra Cấu Trúc",0.32),
        ("Giao Diện..",0.26),
        ("Môi Trường",0.22),
        ("Cấu Trúc",0.16),
    ]
    for idx, (label, dur) in enumerate(steps):
        t0, k = time.time(), 0
        while time.time() - t0 < dur:
            s = AEBT_HA[k % len(AEBT_HA)]
            col = RAINBOW[(idx + k) % len(RAINBOW)]
            sys.stdout.write(f"\r  {col}{s}{R}  {AEBT_HoaiAn_WHITE}{label:<34}{R}  {AEBT_HoaiAn_GRAYD}···{R}    ")
            sys.stdout.flush()
            time.sleep(0.04); k += 1
        sys.stdout.write(f"\r  {AEBT_HoaiAn_GREEN}✓{R}  {AEBT_HoaiAn_WHITE}{label:<34}{R}  {AEBT_HoaiAn_GREEN}{B}OK{R}      \n")
        sys.stdout.flush()
    print()
#hngH̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷
def fx_progress(label, duration=1.2, width=36):
    print()
    t0 = time.time()
    while True:
        pct = min(1.0, (time.time() - t0) / duration)
        eased = 1 - (1 - pct) ** 2
        p = eased * 100
        sys.stdout.write(
            f"\r  {AEBT_HoaiAn_CYAN}>{R}  {AEBT_HoaiAn_WHITE}{B}{label:<16}{R}  "
            f"{AEBT_HoaiAn_GRAYD}[{R}{progress_bar(p, width)}{AEBT_HoaiAn_GRAYD}]{R}  "
            f"{gradient_text(f'{p:3.0f}%', int(p))}  "
        )
        sys.stdout.flush()
        if pct >= 1.0: break
        time.sleep(0.02)
    sys.stdout.write(
        f"\r  {AEBT_HoaiAn_GREEN}✓{R}  {AEBT_HoaiAn_WHITE}{B}{label:<16}{R}  "
        f"{AEBT_HoaiAn_GRAYD}[{R}{progress_bar(100, width)}{AEBT_HoaiAn_GRAYD}]{R}  "
        f"{AEBT_HoaiAn_GREEN}{B}DONE{R}      \n\n"
    )
    sys.stdout.flush()
#hngH̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷
def print_banner(srv_n="", members=0):
    _clr()
    W = 62
    print()
    for i, line in enumerate(AEBT_ART):
        print(f"  {gradient_text(line, i*4)}")
    print(f"  {gradient_line(W)}")
#hngH̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷
    title = f"  {AEBT_HoaiAn_GRAYD}◆{R}  {gradient_text(BRAND, 3)}  {AEBT_HoaiAn_GRAYD}◆{R}"
    print(f"  {_pad(title, W, 'center')}")
    print(f"  {_pad(f'{AEBT_HoaiAn_GRAYD}by {AEBT_HoaiAn_WHITE}{AUTHOR}  ·  {AEBT_HoaiAn_GRAY}{VERSION}{R}', W, 'center')}")
    print(f"  {gradient_line(W)}")
#hngH̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷
    if srv_n:
        st = CURRENT_STATUS
        if "kết nối" in st.lower():    st_col = AEBT_HoaiAn_ORANGE
        elif "sẵn sàng" in st.lower(): st_col = AEBT_HoaiAn_GREEN
        elif "hoàn tất" in st.lower(): st_col = AEBT_HoaiAn_CYAN
        else:                          st_col = AEBT_HoaiAn_GRAY
#hngH̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷
        print()
        print(f"  {AEBT_HoaiAn_CYAN}>{R}  {AEBT_HoaiAn_GRAY}STATUS{R}   {st_col}{B}● {_trunc(st, 30)}{R}")
        print(f"  {AEBT_HoaiAn_CYAN}>{R}  {AEBT_HoaiAn_GRAY}SERVER{R}   {AEBT_HoaiAn_WHITE}{B}{_trunc(srv_n or '-', 30)}{R}")
        print(f"  {AEBT_HoaiAn_CYAN}>{R}  {AEBT_HoaiAn_GRAY}MEMBERS{R}  {AEBT_HoaiAn_YELLOW}{B}{members}{R}")
        print()
        print(f"  {gradient_line(W)}")
    print()
#hngH̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷
def _in_menu():
    W = 62
    print(f"  {gradient_line(W)}")
    menu_title = gradient_text("NUKE-AEBT", 0)
    print(f"  {_pad(menu_title, W, 'center')}")
    print(f"  {gradient_line(W)}")
#hngH̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷
    opts = [
        ("01", "Đổi tên Kênh",        AEBT_HoaiAn_CYAN),
        ("02", "Xóa All Kênh",        AEBT_HoaiAn_RED),
        ("03", "Tạo Kênh Text",       AEBT_HoaiAn_MINT),
        ("04", "Tạo Kênh Voice",      AEBT_HoaiAn_MINT),
        ("05", "Nuke Server",         AEBT_HoaiAn_RED),
        ("06", "Nuke Voice",          AEBT_HoaiAn_ORANGE),
        ("07", "Nuke Danh Mục",       AEBT_HoaiAn_ORANGE),
        ("08", "Kick Members",        AEBT_HoaiAn_YELLOW),
        ("09", "Spam Tin Nhắn",       AEBT_HoaiAn_PURPLE),
        ("10", "Đổi tên Bot",         AEBT_HoaiAn_BLUE),
        ("11", "Đổi tên Server",      AEBT_HoaiAn_PINK),
        ("12", "Tạo Vai Trò",         AEBT_HoaiAn_GREEN),
        ("13", "Ghost Ping",          AEBT_HoaiAn_PINK),
        ("14", "Đổi tên Thành Viên",  AEBT_HoaiAn_CYAN),
        ("15", "Xóa Emoji",           AEBT_HoaiAn_GRAY),
        ("16", "Xóa Sticker",         AEBT_HoaiAn_GRAY),
        ("17", "Spam Everyone",       AEBT_HoaiAn_RED),
        ("18", "Exit",                AEBT_HoaiAn_GRAYD),
    ]
    for code, name, col in opts:
        line = f"  {col}{B}║{R}  {AEBT_HoaiAn_GRAYD}『{R}{col}{B}{code}{R}{AEBT_HoaiAn_GRAYD}』{R}   {AEBT_HoaiAn_WHITE}{name}{R}"
        print(f"  {_pad(line, W)}")
#hngH̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷
    print(f"  {gradient_line(W)}")
    print(f"  {AEBT_HoaiAn_CYAN}~{R}  {AEBT_HoaiAn_WHITE}Chọn{R}{AEBT_HoaiAn_GRAYD}[01-18]{R}  {AEBT_HoaiAn_CYAN}>>{R} ", end="", flush=True)
#hngH̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷
def log(level, msg):
    icons = {
        "ok":   f"{AEBT_HoaiAn_GREEN}✓{R}",
        "del":  f"{AEBT_HoaiAn_RED}✕{R}",
        "add":  f"{AEBT_HoaiAn_MINT}✚{R}",
        "kick": f"{AEBT_HoaiAn_ORANGE}⇢{R}",
        "spam": f"{AEBT_HoaiAn_PURPLE}⚡{R}",
        "err":  f"{AEBT_HoaiAn_RED}!{R}",
        "info": f"{AEBT_HoaiAn_CYAN}➜{R}",
    }
    print(f"  {_time()}  {icons.get(level, '·')}  {AEBT_HoaiAn_GRAY}{msg}{R}")
#hngH̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷
async def _ainput(prompt):
    loop = asyncio.get_event_loop()
    return await loop.run_in_executor(None, input, prompt)
#hngH̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷
def _ask_int_blocking(prompt):
    while True:
        try:
            return int(input(prompt).strip())
        except ValueError:
            print(f"  {AEBT_HoaiAn_RED}✕{R}  {AEBT_HoaiAn_WHITE}Vui lòng nhập số nguyên.{R}")
async def _safe_delete(c):
    try:
        await c.delete(); return True
    except: return False
#hngH̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷
async def _safe_delete_role(r):
    if r.is_default() or r.managed: return False
    try:
        await r.delete(); return True
    except: return False
#hngH̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷
async def _safe_create_text(guild, name):
    for attempt in range(3):
        try:
            return await guild.create_text_channel(name)
        except discord.HTTPException as e:
            if e.status == 429:
                await asyncio.sleep(1.5 * (attempt + 1))
            else:
                return None
        except:
            return None
    return None
#hngH̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷
async def _safe_create_voice(guild, name):
    for attempt in range(3):
        try:
            return await guild.create_voice_channel(name)
        except discord.HTTPException as e:
            if e.status == 429:
                await asyncio.sleep(1.5 * (attempt + 1))
            else:
                return None
        except:
            return None
    return None
#hngH̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷
async def _safe_kick(m):
    try:
        await m.kick(reason="Nuked"); return True
    except: return False
#hngH̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷
async def _safe_create_role(guild, name):
    try:
        return await guild.create_role(name=name, reason="Nuked")
    except: return None
#hngH̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷
async def _safe_create_category(guild, name):
    try:
        return await guild.create_category(name=name)
    except: return None
#hngH̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷
async def worker_delete_channel(c):
    ok = await _safe_delete(c)
    if ok:
        log("del", f"Đã hủy kênh   {AEBT_HoaiAn_GRAY}#{c.name}{R}")
#hngH̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷
async def worker_delete_role_batch(roles, batch_size=10):
    deleted = 0
    failed = 0
    for i in range(0, len(roles), batch_size):
        batch = roles[i:i+batch_size]
        tasks = [asyncio.create_task(_safe_delete_role(r)) for r in batch]
        results = await asyncio.gather(*tasks)
        for r, ok in zip(batch, results):
            if ok:
                deleted += 1
                log("del", f"Đã xóa vai trò   {AEBT_HoaiAn_GRAY}{r.name}{R}")
            else:
                failed += 1
        await asyncio.sleep(0.05)
    log("info", f"Xóa role xong: {AEBT_HoaiAn_GREEN}{deleted}{R} thành công, {AEBT_HoaiAn_RED}{failed}{R} lỗi")
#hngH̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷
async def worker_create_text(guild, name, sem=None, msg=None):
    if sem:
        async with sem:
            c = await _safe_create_text(guild, name)
    else:
        c = await _safe_create_text(guild, name)
    if not c:
        return
    log("add", f"Đã tạo kênh chữ   {AEBT_HoaiAn_CYAN}#{name}{R}")
    if msg:
        await asyncio.sleep(0.3)
        try:
            await c.send(msg)
            log("spam", f"Đã gửi tin vào {AEBT_HoaiAn_GRAY}#{c.name}{R}")
        except: pass
#hngH̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷
async def worker_create_voice(guild, name, sem=None):
    if sem:
        async with sem:
            c = await _safe_create_voice(guild, name)
    else:
        c = await _safe_create_voice(guild, name)
    if c:
        log("add", f"Đã tạo kênh thoại   {AEBT_HoaiAn_CYAN}{name}{R}")
#hngH̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷H̷o̷a̷i̷A̷n̷
async def worker_kick_batch(members, batch_size=15):
    kicked = 0
    failed = 0
    for i in range(0, len(members), batch_size):
        batch = members[i:i+batch_size]
        tasks = [asyncio.create_task(_safe_kick(m)) for m in batch]
        results = await asyncio.gather(*tasks)
        for m, ok in zip(batch, results):
            if ok:
                kicked += 1
                log("kick", f"Đã kick   {AEBT_HoaiAn_WHITE}{m.name}{R}")
            else:
                failed += 1
        await asyncio.sleep(0.05)
    log("info", f"Kick xong: {AEBT_HoaiAn_GREEN}{kicked}{R} thành công, {AEBT_HoaiAn_RED}{failed}{R} lỗi")

async def worker_create_role_batch(guild, name, amount, batch_size=10):
    created = 0
    failed = 0
    for i in range(0, amount, batch_size):
        chunk = min(batch_size, amount - i)
        tasks = [asyncio.create_task(_safe_create_role(guild, name)) for _ in range(chunk)]
        results = await asyncio.gather(*tasks)
        for r in results:
            if r:
                created += 1
                log("add", f"Đã tạo vai trò   {AEBT_HoaiAn_CYAN}{name}{R}")
            else:
                failed += 1
        await asyncio.sleep(0.05)
    log("info", f"Tạo role xong: {AEBT_HoaiAn_GREEN}{created}{R} thành công, {AEBT_HoaiAn_RED}{failed}{R} lỗi")

async def worker_create_category_batch(guild, name, amount, batch_size=10):
    created = 0
    failed = 0
    for i in range(0, amount, batch_size):
        chunk = min(batch_size, amount - i)
        tasks = [asyncio.create_task(_safe_create_category(guild, name)) for _ in range(chunk)]
        results = await asyncio.gather(*tasks)
        for c in results:
            if c:
                created += 1
                log("add", f"Đã tạo danh mục   {AEBT_HoaiAn_CYAN}{name}{R}")
            else:
                failed += 1
        await asyncio.sleep(0.05)
    log("info", f"Tạo category xong: {AEBT_HoaiAn_GREEN}{created}{R} thành công, {AEBT_HoaiAn_RED}{failed}{R} lỗi")

async def worker_ghost_ping(guild, user_input, times=10):
    member = None
    if user_input.isdigit():
        uid = int(user_input)
        member = guild.get_member(uid)
        if not member:
            try:
                member = await guild.fetch_member(uid)
            except:
                log("err", f"Không tìm thấy ID {uid} trong server")
                return 0
    else:
        query = user_input.lstrip("@").lower()
        for m in guild.members:
            names = [m.name.lower(), m.display_name.lower(), (m.global_name or "").lower()]
            if query in names:
                member = m
                break
        if not member:
            log("err", f"Không tìm thấy ai tên '{user_input}' trong server")
            return 0

    channel = guild.system_channel
    if not channel:
        tcs = guild.text_channels
        if not tcs:
            log("err", "Server không có kênh text nào")
            return 0
        channel = tcs[0]

    count = 0
    for i in range(times):
        try:
            msg = await channel.send(f"{member.mention}")
            await asyncio.sleep(0.3)
            await msg.delete()
            count += 1
            log("ok", f"Ghost ping {AEBT_HoaiAn_WHITE}{member.name}{R}  [{i+1}/{times}]")
            await asyncio.sleep(0.2)
        except Exception as e:
            log("err", f"Lỗi ghost {member.name}: {_vis(str(e))[:40]}")
    return count

async def worker_spam_channel(c, msg, repeat):
    body = "\n".join([msg] * repeat)
    if len(body) > 1900:
        body = body[:1900] + "\n..."
    for attempt in range(5):
        try:
            await asyncio.wait_for(c.send(body), timeout=15)
            log("spam", f"Đã gửi 1 tin × {AEBT_HoaiAn_WHITE}{repeat}{R} dòng → {AEBT_HoaiAn_GRAY}#{c.name}{R}")
            return True
        except asyncio.TimeoutError:
            log("err", f"Timeout gửi #{c.name}")
            return False
        except discord.HTTPException as e:
            if e.status == 429:
                wait = getattr(e, "retry_after", 2.0)
                log("info", f"Rate limit #{c.name} — chờ {wait:.1f}s")
                await asyncio.sleep(wait + 0.5)
            elif e.status == 503:
                log("info", f"503 quá tải #{c.name} — thử lại 3s")
                await asyncio.sleep(3)
            else:
                log("err", f"Gửi fail #{c.name}: {e.status}")
                return False
        except Exception as e:
            log("err", f"Lỗi #{c.name}: {_vis(str(e))[:40]}")
            return False
    return False

async def worker_spam_everyone(c, msg, count, gap=0.3):
    sent = 0
    for i in range(count):
        body = f"@everyone {msg}"
        for attempt in range(3):
            try:
                await asyncio.wait_for(c.send(body), timeout=10)
                sent += 1
                log("spam", f"[{i+1}/{count}] @everyone → {AEBT_HoaiAn_GRAY}#{c.name}{R}")
                break
            except asyncio.TimeoutError:
                break
            except discord.HTTPException as e:
                if e.status == 429:
                    wait = getattr(e, "retry_after", 1.5)
                    await asyncio.sleep(wait + 0.3)
                elif e.status == 503:
                    await asyncio.sleep(2)
                else:
                    break
            except:
                break
        await asyncio.sleep(gap)
    return sent

async def worker_rename_bot(new_name):
    try:
        await bot.user.edit(username=new_name)
        log("ok", f"Đã đổi tên bot → {AEBT_HoaiAn_CYAN}{B}{new_name}{R}")
        return True
    except discord.HTTPException as e:
        if e.status == 429:
            log("err", f"Rate limit đổi tên bot (2 lần/giờ). Thử lại sau.")
        else:
            log("err", f"Không đổi được tên bot: {e.text or e}")
        return False
    except Exception as e:
        log("err", f"Lỗi: {e}")
        return False

async def worker_rename_guild(guild, new_name):
    try:
        await guild.edit(name=new_name)
        log("ok", f"Đã đổi tên server → {AEBT_HoaiAn_CYAN}{B}{new_name}{R}")
        return True
    except discord.HTTPException as e:
        if e.status == 429:
            log("err", f"Rate limit đổi tên server (2 lần/giờ).")
        else:
            log("err", f"Không đổi được tên server: {e.text or e}")
        return False
    except Exception as e:
        log("err", f"Lỗi: {e}")
        return False

async def worker_rename_guild_desc(guild, new_name, new_desc):
    try:
        await guild.edit(name=new_name, description=new_desc)
        log("ok", f"Đã đổi tên + mô tả server → {AEBT_HoaiAn_CYAN}{B}{new_name}{R}")
        return True
    except discord.HTTPException as e:
        if e.status == 429:
            log("err", f"Rate limit đổi server (2 lần/giờ).")
        else:
            log("err", f"Không đổi được server: {e.text or e}")
        return False
    except Exception as e:
        log("err", f"Lỗi: {e}")
        return False

async def worker_rename_member(m, new_name):
    try:
        await m.edit(nick=new_name, reason="Nuked")
        log("ok", f"Đã đổi tên   {AEBT_HoaiAn_WHITE}{m.name}{R} → {AEBT_HoaiAn_CYAN}{new_name}{R}")
        return True
    except discord.Forbidden:
        return False
    except discord.HTTPException as e:
        if e.status == 429:
            await asyncio.sleep(getattr(e, "retry_after", 1.5) + 0.3)
            try:
                await m.edit(nick=new_name, reason="Nuked")
                return True
            except: pass
        return False
    except:
        return False

async def worker_rename_all_members(guild, new_name, batch_size=10):
    renamed = 0
    failed = 0
    members = [m for m in guild.members
               if m.id != guild.owner_id and m.id != bot.user.id and not m.bot]
    log("info", f"Tổng {AEBT_HoaiAn_WHITE}{len(members)}{R} thành viên cần đổi tên")

    for i in range(0, len(members), batch_size):
        batch = members[i:i+batch_size]
        tasks = [asyncio.create_task(worker_rename_member(m, new_name)) for m in batch]
        results = await asyncio.gather(*tasks)
        for ok in results:
            if ok: renamed += 1
            else:  failed += 1
        await asyncio.sleep(0.1)

    log("info", f"Đổi tên xong: {AEBT_HoaiAn_GREEN}{renamed}{R} thành công, {AEBT_HoaiAn_RED}{failed}{R} lỗi")

async def worker_delete_emoji(e):
    try:
        await e.delete(reason="Nuked")
        log("del", f"Đã xóa emoji   {AEBT_HoaiAn_GRAY}:{e.name}:{R}")
        return True
    except discord.Forbidden:
        return False
    except discord.HTTPException as ex:
        if ex.status == 429:
            await asyncio.sleep(getattr(ex, "retry_after", 1.5) + 0.3)
            try:
                await e.delete(reason="Nuked")
                return True
            except: pass
        return False
    except:
        return False

async def worker_delete_all_emojis(guild, batch_size=10):
    deleted = 0
    failed = 0
    emojis = list(guild.emojis)
    if not emojis:
        log("info", "Server không có emoji nào")
        return
    log("info", f"Tổng {AEBT_HoaiAn_WHITE}{len(emojis)}{R} emoji cần xóa")

    for i in range(0, len(emojis), batch_size):
        batch = emojis[i:i+batch_size]
        tasks = [asyncio.create_task(worker_delete_emoji(e)) for e in batch]
        results = await asyncio.gather(*tasks)
        for ok in results:
            if ok: deleted += 1
            else:  failed += 1
        await asyncio.sleep(0.1)

    log("info", f"Xóa emoji xong: {AEBT_HoaiAn_GREEN}{deleted}{R} thành công, {AEBT_HoaiAn_RED}{failed}{R} lỗi")

async def worker_delete_sticker(s):
    try:
        await s.delete(reason="Nuked")
        log("del", f"Đã xóa sticker   {AEBT_HoaiAn_GRAY}{s.name}{R}")
        return True
    except discord.Forbidden:
        return False
    except discord.HTTPException as ex:
        if ex.status == 429:
            await asyncio.sleep(getattr(ex, "retry_after", 1.5) + 0.3)
            try:
                await s.delete(reason="Nuked")
                return True
            except: pass
        return False
    except:
        return False

async def worker_delete_all_stickers(guild, batch_size=10):
    deleted = 0
    failed = 0
    stickers = list(guild.stickers)
    if not stickers:
        log("info", "Server không có sticker nào")
        return
    log("info", f"Tổng {AEBT_HoaiAn_WHITE}{len(stickers)}{R} sticker cần xóa")

    for i in range(0, len(stickers), batch_size):
        batch = stickers[i:i+batch_size]
        tasks = [asyncio.create_task(worker_delete_sticker(s)) for s in batch]
        results = await asyncio.gather(*tasks)
        for ok in results:
            if ok: deleted += 1
            else:  failed += 1
        await asyncio.sleep(0.1)

    log("info", f"Xóa sticker xong: {AEBT_HoaiAn_GREEN}{deleted}{R} thành công, {AEBT_HoaiAn_RED}{failed}{R} lỗi")

async def worker_rename_channel(c, new_name):
    try:
        await c.edit(name=new_name, reason="Nuked")
        log("ok", f"Đã đổi tên kênh   {AEBT_HoaiAn_GRAY}#{c.name}{R} → {AEBT_HoaiAn_CYAN}{new_name}{R}")
        return True
    except discord.Forbidden:
        return False
    except discord.HTTPException as e:
        if e.status == 429:
            await asyncio.sleep(getattr(e, "retry_after", 1.5) + 0.3)
            try:
                await c.edit(name=new_name, reason="Nuked")
                return True
            except: pass
        return False
    except:
        return False

async def worker_rename_all_channels(guild, new_name, batch_size=10):
    renamed = 0
    failed = 0
    chans = [c for c in guild.channels if not isinstance(c, discord.CategoryChannel)]
    if not chans:
        log("info", "Server không có kênh nào")
        return
    log("info", f"Tổng {AEBT_HoaiAn_WHITE}{len(chans)}{R} kênh cần đổi tên")

    for i in range(0, len(chans), batch_size):
        batch = chans[i:i+batch_size]
        tasks = [asyncio.create_task(worker_rename_channel(c, new_name)) for c in batch]
        results = await asyncio.gather(*tasks)
        for ok in results:
            if ok: renamed += 1
            else:  failed += 1
        await asyncio.sleep(0.1)

    log("info", f"Đổi tên kênh xong: {AEBT_HoaiAn_GREEN}{renamed}{R} thành công, {AEBT_HoaiAn_RED}{failed}{R} lỗi")
async def menu_loop(guild):
    global CURRENT_STATUS
    while True:
        CURRENT_STATUS = "Sẵn sàng"
        print_banner(guild.name, guild.member_count)
        _in_menu()
        raw = (await _ainput("")).strip()
        choice = raw.lstrip("0") or "0"

        if choice == "18":
            print(f"\n  {AEBT_HoaiAn_PINK}{B}◢◤{R}  {AEBT_HoaiAn_WHITE}Tạm biệt cậu..!{R}\n")
            await bot.close(); break

        elif choice == "1":
            CURRENT_STATUS = "Đang đổi tên kênh..."
            new_name = (await _ainput(f"  {AEBT_HoaiAn_CYAN}▸{R} {AEBT_HoaiAn_WHITE}Tên mới cho tất cả kênh{R} {AEBT_HoaiAn_GRAYD}:{R} ")).strip()
            if new_name:
                fx_progress("ĐỔI TÊN KÊNH", 1.0, 36)
                await worker_rename_all_channels(guild, new_name, batch_size=10)
            CURRENT_STATUS = "Hoàn tất"

        elif choice == "2":
            CURRENT_STATUS = "Đang xóa all kênh..."
            xac_nhan = (await _ainput(f"  {AEBT_HoaiAn_CYAN}▸{R} {AEBT_HoaiAn_WHITE}Xóa tất cả kênh? [y/n]{R} {AEBT_HoaiAn_GRAYD}:{R} ")).strip().lower()
            if xac_nhan in ("y", "yes", "có", "co"):
                fx_progress("XÓA ALL KÊNH", 1.0, 36)
                chans = list(guild.channels)
                if chans:
                    await asyncio.gather(*[worker_delete_channel(c) for c in chans])
            else:
                log("info", "Đã hủy")
            CURRENT_STATUS = "Hoàn tất"

        elif choice == "3":
            CURRENT_STATUS = "Đang tạo kênh text..."
            name   = (await _ainput(f"  {AEBT_HoaiAn_CYAN}▸{R} {AEBT_HoaiAn_WHITE}Tên kênh text mới{R} {AEBT_HoaiAn_GRAYD}:{R} ")).strip()
            amount = await asyncio.get_event_loop().run_in_executor(
                None, _ask_int_blocking,
                f"  {AEBT_HoaiAn_CYAN}▸{R} {AEBT_HoaiAn_WHITE}Số lượng kênh text{R} {AEBT_HoaiAn_GRAYD}:{R} ")
            if amount > 0:
                fx_progress("TẠO KÊNH TEXT", 1.0, 36)
                sem = asyncio.Semaphore(10)
                await asyncio.gather(*[worker_create_text(guild, name, sem) for _ in range(amount)])
            CURRENT_STATUS = "Hoàn tất"

        elif choice == "4":
            CURRENT_STATUS = "Đang tạo kênh voice..."
            name   = (await _ainput(f"  {AEBT_HoaiAn_CYAN}▸{R} {AEBT_HoaiAn_WHITE}Tên kênh voice mới{R} {AEBT_HoaiAn_GRAYD}:{R} ")).strip()
            amount = await asyncio.get_event_loop().run_in_executor(
                None, _ask_int_blocking,
                f"  {AEBT_HoaiAn_CYAN}▸{R} {AEBT_HoaiAn_WHITE}Số lượng kênh voice{R} {AEBT_HoaiAn_GRAYD}:{R} ")
            if amount > 0:
                fx_progress("TẠO KÊNH VOICE", 1.0, 36)
                sem = asyncio.Semaphore(10)
                await asyncio.gather(*[worker_create_voice(guild, name, sem) for _ in range(amount)])
            CURRENT_STATUS = "Hoàn tất"

        elif choice == "5":
            name   = (await _ainput(f"  {AEBT_HoaiAn_CYAN}▸{R} {AEBT_HoaiAn_WHITE}Tên kênh chữ mới{R} {AEBT_HoaiAn_GRAYD}:{R} ")).strip()
            amount = await asyncio.get_event_loop().run_in_executor(
                None, _ask_int_blocking,
                f"  {AEBT_HoaiAn_CYAN}▸{R} {AEBT_HoaiAn_WHITE}Số lượng cần tạo{R} {AEBT_HoaiAn_GRAYD}:{R} ")
            msg    = (await _ainput(f"  {AEBT_HoaiAn_CYAN}▸{R} {AEBT_HoaiAn_WHITE}Nội dung tin (Enter bỏ qua){R} {AEBT_HoaiAn_GRAYD}:{R} ")).strip()
            CURRENT_STATUS = "Đang xóa kênh..."
            fx_progress("QUÉT KÊNH CŨ", 1.0, 36)
            chans = list(guild.channels)
            if chans:
                await asyncio.gather(*[worker_delete_channel(c) for c in chans])
            CURRENT_STATUS = "Đang tạo kênh chữ..."
            fx_progress("TẠO KÊNH CHỮ", 1.0, 36)
            sem = asyncio.Semaphore(10)
            await asyncio.gather(*[worker_create_text(guild, name, sem, msg) for _ in range(amount)])
            CURRENT_STATUS = "Hoàn tất"
            print()
            log("info", f"Hãy chọn {AEBT_HoaiAn_PURPLE}{B}09{AEBT_HoaiAn_WHITE} để spam nhiều tin vào mỗi kênh")

        elif choice == "6":
            name   = (await _ainput(f"  {AEBT_HoaiAn_CYAN}▸{R} {AEBT_HoaiAn_WHITE}Tên kênh thoại mới{R} {AEBT_HoaiAn_GRAYD}:{R} ")).strip()
            amount = await asyncio.get_event_loop().run_in_executor(
                None, _ask_int_blocking,
                f"  {AEBT_HoaiAn_CYAN}▸{R} {AEBT_HoaiAn_WHITE}Số lượng cần tạo{R} {AEBT_HoaiAn_GRAYD}:{R} ")
            CURRENT_STATUS = "Đang xóa kênh..."
            fx_progress("QUÉT KÊNH CŨ", 1.0, 36)
            chans = list(guild.channels)
            if chans:
                await asyncio.gather(*[worker_delete_channel(c) for c in chans])
            CURRENT_STATUS = "Đang tạo kênh thoại..."
            fx_progress("TẠO KÊNH THOẠI", 1.0, 36)
            sem = asyncio.Semaphore(10)
            await asyncio.gather(*[worker_create_voice(guild, name, sem) for _ in range(amount)])
            CURRENT_STATUS = "Hoàn tất"

        elif choice == "7":
            CURRENT_STATUS = "Đang nuke danh mục..."
            name   = (await _ainput(f"  {AEBT_HoaiAn_CYAN}▸{R} {AEBT_HoaiAn_WHITE}Tên danh mục mới{R} {AEBT_HoaiAn_GRAYD}:{R} ")).strip()
            amount = await asyncio.get_event_loop().run_in_executor(
                None, _ask_int_blocking,
                f"  {AEBT_HoaiAn_CYAN}▸{R} {AEBT_HoaiAn_WHITE}Số lượng danh mục{R} {AEBT_HoaiAn_GRAYD}:{R} ")
            CURRENT_STATUS = "Đang xóa kênh + danh mục cũ..."
            fx_progress("QUÉT DANH MỤC CŨ", 1.0, 36)
            chans = list(guild.channels)
            if chans:
                await asyncio.gather(*[worker_delete_channel(c) for c in chans])
            CURRENT_STATUS = "Đang tạo danh mục mới..."
            fx_progress("TẠO DANH MỤC", 1.0, 36)
            await worker_create_category_batch(guild, name, amount, batch_size=10)
            CURRENT_STATUS = "Hoàn tất"

        elif choice == "8":
            CURRENT_STATUS = "Đang kick members..."
            fx_progress("KICK MEMBERS", 1.0, 36)
            members = [m for m in guild.members
                       if m.id != guild.owner_id and m.id != bot.user.id and not m.bot]
            log("info", f"Tổng {AEBT_HoaiAn_WHITE}{len(members)}{R} thành viên cần kick")
            await worker_kick_batch(members, batch_size=15)
            CURRENT_STATUS = "Hoàn tất"

        elif choice == "9":
            msg    = (await _ainput(f"  {AEBT_HoaiAn_CYAN}▸{R} {AEBT_HoaiAn_WHITE}Nội dung tin{R} {AEBT_HoaiAn_GRAYD}:{R} ")).strip()
            repeat = await asyncio.get_event_loop().run_in_executor(
                None, _ask_int_blocking,
                f"  {AEBT_HoaiAn_CYAN}▸{R} {AEBT_HoaiAn_WHITE}Số dòng lặp mỗi tin{R} {AEBT_HoaiAn_GRAYD}:{R} ")
            CURRENT_STATUS = "Đang spam tin nhắn..."
            fx_progress("SPAM TIN NHẮN", 1.0, 36)
            channels = list(guild.text_channels)
            log("info", f"Bot  ·  {AEBT_HoaiAn_WHITE}{len(channels)}{R} kênh × 1 tin ({repeat} dòng)")

            ok_count = 0
            fail_count = 0
            sem = asyncio.Semaphore(3)
            async def _one(c):
                nonlocal ok_count, fail_count
                async with sem:
                    try:
                        ok = await worker_spam_channel(c, msg, repeat)
                        if ok: ok_count += 1
                        else:  fail_count += 1
                    except Exception as e:
                        fail_count += 1
                        log("err", f"Lỗi #{c.name}: {_vis(str(e))[:40]}")
                    await asyncio.sleep(0.5)
            await asyncio.gather(*[_one(c) for c in channels])
            log("info", f"Kết quả: {AEBT_HoaiAn_GREEN}{ok_count}{R} thành công, {AEBT_HoaiAn_RED}{fail_count}{R} lỗi / {len(channels)}")
            CURRENT_STATUS = "Hoàn tất"

        elif choice == "10":
            CURRENT_STATUS = "Đang đổi tên bot..."
            new_name = (await _ainput(f"  {AEBT_HoaiAn_CYAN}▸{R} {AEBT_HoaiAn_WHITE}Tên bot mới{R} {AEBT_HoaiAn_GRAYD}:{R} ")).strip()
            if new_name:
                fx_progress("ĐỔI TÊN BOT", 0.6, 36)
                await worker_rename_bot(new_name)
            CURRENT_STATUS = "Hoàn tất"

        elif choice == "11":
            CURRENT_STATUS = "Đang đổi tên server..."
            new_name = (await _ainput(f"  {AEBT_HoaiAn_CYAN}▸{R} {AEBT_HoaiAn_WHITE}Tên server mới{R} {AEBT_HoaiAn_GRAYD}:{R} ")).strip()
            if not new_name:
                new_name = guild.name
            change_desc = (await _ainput(f"  {AEBT_HoaiAn_CYAN}▸{R} {AEBT_HoaiAn_WHITE}Đổi mô tả server?{R} {AEBT_HoaiAn_GRAYD}[y/n]:{R} ")).strip().lower()
            new_desc = None
            if change_desc in ("y", "yes", "có", "co"):
                new_desc = (await _ainput(f"  {AEBT_HoaiAn_CYAN}▸{R} {AEBT_HoaiAn_WHITE}Mô tả mới{R} {AEBT_HoaiAn_GRAYD}:{R} ")).strip()
            fx_progress("ĐỔI TÊN SERVER", 0.6, 36)
            if new_desc is not None:
                await worker_rename_guild_desc(guild, new_name, new_desc)
            else:
                await worker_rename_guild(guild, new_name)
            CURRENT_STATUS = "Hoàn tất"

        elif choice == "12":
            CURRENT_STATUS = "Đang tạo vai trò..."
            xoa_cu = (await _ainput(f"  {AEBT_HoaiAn_CYAN}▸{R} {AEBT_HoaiAn_WHITE}Xóa tất cả vai trò cũ?{R} {AEBT_HoaiAn_GRAYD}[y/n]:{R} ")).strip().lower()
            if xoa_cu in ("y", "yes", "có", "co"):
                roles = [r for r in guild.roles if not r.is_default() and not r.managed]
                if roles:
                    CURRENT_STATUS = "Đang xóa vai trò cũ..."
                    fx_progress("XÓA VAI TRÒ CŨ", 0.8, 36)
                    await worker_delete_role_batch(roles, batch_size=10)
            name   = (await _ainput(f"  {AEBT_HoaiAn_CYAN}▸{R} {AEBT_HoaiAn_WHITE}Tên vai trò{R} {AEBT_HoaiAn_GRAYD}:{R} ")).strip()
            amount = await asyncio.get_event_loop().run_in_executor(
                None, _ask_int_blocking,
                f"  {AEBT_HoaiAn_CYAN}▸{R} {AEBT_HoaiAn_WHITE}Số lượng vai trò{R} {AEBT_HoaiAn_GRAYD}:{R} ")
            fx_progress("TẠO VAI TRÒ", 0.8, 36)
            await worker_create_role_batch(guild, name, amount, batch_size=10)
            CURRENT_STATUS = "Hoàn tất"

        elif choice == "13":
            CURRENT_STATUS = "Đang ghost ping..."
            n = await asyncio.get_event_loop().run_in_executor(
                None, _ask_int_blocking,
                f"  {AEBT_HoaiAn_CYAN}▸{R} {AEBT_HoaiAn_WHITE}Số người muốn ghost{R} {AEBT_HoaiAn_GRAYD}:{R} ")
            if n <= 0:
                log("err", "Số người phải > 0")
            else:
                ids = []
                for i in range(n):
                    uid = (await _ainput(f"  {AEBT_HoaiAn_CYAN}▸{R} {AEBT_HoaiAn_WHITE}ID hoặc tên người {i+1}{R} {AEBT_HoaiAn_GRAYD}:{R} ")).strip()
                    ids.append(uid)
                fx_progress("GHOST PING", 0.8, 36)
                total = 0
                for uid in ids:
                    count = await worker_ghost_ping(guild, uid, times=10)
                    total += count
                log("info", f"Ghost xong: {AEBT_HoaiAn_GREEN}{total}{R} lần thành công")
            CURRENT_STATUS = "Hoàn tất"

        elif choice == "14":
            CURRENT_STATUS = "Đang đổi tên thành viên..."
            new_nick = (await _ainput(f"  {AEBT_HoaiAn_CYAN}▸{R} {AEBT_HoaiAn_WHITE}Tên mới cho tất cả thành viên{R} {AEBT_HoaiAn_GRAYD}:{R} ")).strip()
            if new_nick:
                fx_progress("ĐỔI TÊN THÀNH VIÊN", 1.0, 36)
                await worker_rename_all_members(guild, new_nick, batch_size=10)
            CURRENT_STATUS = "Hoàn tất"

        elif choice == "15":
            CURRENT_STATUS = "Đang xóa emoji..."
            fx_progress("XÓA EMOJI", 1.0, 36)
            await worker_delete_all_emojis(guild, batch_size=10)
            CURRENT_STATUS = "Hoàn tất"

        elif choice == "16":
            CURRENT_STATUS = "Đang xóa sticker..."
            fx_progress("XÓA STICKER", 1.0, 36)
            await worker_delete_all_stickers(guild, batch_size=10)
            CURRENT_STATUS = "Hoàn tất"

        elif choice == "17":
            CURRENT_STATUS = "Đang spam everyone..."
            msg   = (await _ainput(f"  {AEBT_HoaiAn_CYAN}▸{R} {AEBT_HoaiAn_WHITE}Nội dung tin{R} {AEBT_HoaiAn_GRAYD}:{R} ")).strip()
            count = await asyncio.get_event_loop().run_in_executor(
                None, _ask_int_blocking,
                f"  {AEBT_HoaiAn_CYAN}▸{R} {AEBT_HoaiAn_WHITE}Số tin @everyone mỗi kênh{R} {AEBT_HoaiAn_GRAYD}:{R} ")
            fx_progress("SPAM EVERYONE", 1.0, 36)
            channels = list(guild.text_channels)
            log("info", f"Spam @everyone  ·  {AEBT_HoaiAn_WHITE}{len(channels)}{R} kênh × {AEBT_HoaiAn_WHITE}{count}{R} tin  (đa luồng)")

            ok_count = 0
            fail_count = 0
            total_sent = 0
            lock = asyncio.Lock()

            async def _one(c):
                nonlocal ok_count, fail_count, total_sent
                try:
                    s = await worker_spam_everyone(c, msg, count, gap=0.3)
                    async with lock:
                        total_sent += s
                        if s > 0: ok_count += 1
                        else:     fail_count += 1
                except Exception as e:
                    async with lock:
                        fail_count += 1

            await asyncio.gather(*[_one(c) for c in channels])
            log("info", f"Kết quả: {AEBT_HoaiAn_GREEN}{total_sent}{R} tin, {AEBT_HoaiAn_GREEN}{ok_count}{R} kênh OK, {AEBT_HoaiAn_RED}{fail_count}{R} lỗi / {len(channels)}")
            CURRENT_STATUS = "Hoàn tất"

        print()
        await _ainput(f"  {AEBT_HoaiAn_GRAYD}[ Enter để quay lại Menu ]{R}")

boot_sequence()
fx_progress("ĐANG KẾT NỐI", 1.0, 40)
time.sleep(0.3)
_clr()

CURRENT_STATUS = "Đang kết nối..."
print_banner()
print(f"  {AEBT_HoaiAn_GRAYD}───────────────  AUTHENTICATION  ───────────────{R}\n")
token = input(f"  {AEBT_HoaiAn_CYAN}🔑{R} {AEBT_HoaiAn_WHITE}Token bot{R} {AEBT_HoaiAn_GRAYD} :{R} ").strip().replace('"','').replace("'","")
server_id = input(f"  {AEBT_HoaiAn_CYAN}🔎{R} {AEBT_HoaiAn_WHITE}ID Server{R} {AEBT_HoaiAn_GRAYD} :{R} ").strip()
print(f"\n  {AEBT_HoaiAn_GRAYD}────────────────────────────────────────────────{R}\n")

_clr()
print(f"\n  {AEBT_HoaiAn_ORANGE}▸{R}  {AEBT_HoaiAn_WHITE}Đang kết nối...{R}\n")

bot = commands.Bot(command_prefix='!', intents=discord.Intents.all())
_bot_started = False

@bot.event
async def on_ready():
    global _bot_started
    if _bot_started: return
    _bot_started = True

    guild = bot.get_guild(int(server_id))
    _clr()
    if not guild:
        print(f"\n  {AEBT_HoaiAn_RED}✕{R}  {AEBT_HoaiAn_WHITE}Không tìm thấy server với ID đó.{R}\n")
        await bot.close(); return
    await menu_loop(guild)

for _name in ("discord", "discord.client", "discord.gateway",
              "discord.http", "discord.voice", "discord.webhook",
              "aiohttp", "asyncio"):
    logging.getLogger(_name).setLevel(logging.CRITICAL)
logging.getLogger("discord").propagate = False

if __name__ == "__main__":
    try:
        bot.run(token, log_handler=None)
    except KeyboardInterrupt:
        print(f"\n  {AEBT_HoaiAn_GRAYD}Đã dừng.  {GG_TAG}{R}")
