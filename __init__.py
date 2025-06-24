#! /usr/bin/env python
# cython: language_level=3
# distutils: language=c++

from itertools import product, starmap
from math   import gcd
from typing import Tuple, Iterable
from typing import Optional

from numpy import array, matrix

root1:Tuple[int,int] = (2, 1)
root2:Tuple[int,int] = (3, 1)

def child1(m:int, n:int)->Tuple[int,int]:
    assert m > n
    assert gcd(m, n) == 1
    left  = 2 * m - n
    right =     m
    return left, right

def child2(m:int, n:int)->Tuple[int,int]:
    assert m > n
    assert gcd(m, n) == 1
    left  = 2 * m + n
    right =     m
    return left, right

def child3(m:int, n:int)->Tuple[int,int]:
    assert m > n
    assert gcd(m, n) == 1
    left  = 2 * n + m
    right =     n
    return left, right

def coprimes()->Iterable[Tuple[int,int]]:
    yield root1
    yield root2
    f = lambda p, q: p+q
    for m, n in coprimes():
        #yield child1(m, n)
        #yield child2(m, n)
        #yield child3(m, n)
        a = child1(m, n)
        b = child2(m, n)
        c = child3(m, n)
        #C = sorted([a, b, c], key=f)
        C = [a, b, c]
        yield from C

def farey(n:int)->Iterable[Tuple[int,int]]:
    a, b, c, d = 0, 1, 1, n
    while c <= n:
        k = (n + b) // d
        a, b, c, d = c, d, k * c - a, k * d - b
        yield a, b

def calkin_wilf()->Iterable[Tuple[int,int]]:
    a, b = 0, 1
    while True:
        a, b = b, 2*(a//b) * b - a + b
        yield a, b

def parent(a:int, b:int)->Tuple[int,int]:
    assert a > b
    assert gcd(a, b) == 1

    if 1 * b < a < 2 * b:
        left  =     b
        right = 2 * b - a
        return left, right

    if 2 * b < a < 3 * b:
        left  =         b
        right = a - 2 * b

    if 3 * b < a:
        left  = a - 2 * b
        right =         b
        return left, right

    if a == 2 * b:
        assert (a, b) == root1
    if a == 3 * b:
        assert (a, b) == root2

def pythagorean(n:Optional[int]=None)->Iterable[Tuple[int,int,int]]:
    #assert a % 2 == 1
    #assert b % 2 == 0
    #assert gcd(a, b) == 1
    u = matrix([[ 1, 2, 2],[-2,-1,-2],[2,2,3]])
    a = matrix([[ 1, 2, 2],[ 2, 1, 2],[2,2,3]])
    d = matrix([[-1,-2,-2],[ 2, 1, 2],[2,2,3]])
    m = [array([3, 4, 5])]
    f1 = lambda i, j: (i*j).getA1()
    f2 = lambda i   : (n is None) or (i[2] <= n)
    while m:
        yield from m
        g = list(starmap(f1, product(m, (u, a, d))))
        m = list(filter(f2, g))
        #g = ((i*j).getA1() for i in m for j in (u, a, d))
        #m = [i for i in g if n is None or i[2] <= n]
#p = pythagorean()
#while True:
#    a, b, c = next(p)
#    print(f'{a}**2 + {b}**2 = {c}**2')

if __name__ == '__main__':
    cnt = 1
    for a, b in coprimes():
    #for a, b in calkin_wilf():
        print(a, b)
        cnt += 1
        if cnt == 20:
            break
    #print()
    #print()
    #print()
    #for a, b in farey(cnt):
    #    print(a, b)

__author__:str = 'InnovAnon, Inc.' # NOQA
