""" One day, Omar and Havva went to the ice cream shop. There are N different types of ice cream and the shop has  Ai kilogram of each type. Omar wants to eat lots of ice cream, therefore he decided to eat all of the 
N − 1 types of ice cream and leave one type to Havva. Since he wants to eat lots of ice cream, could you print the maximum amount of ice cream that Omar can eat? """

import sys

def solve():
    data = sys.stdin.read().split()
    if not data:
        return
    
    n = int(data[0])
    A = list(map(int, data[1:]))
    
    sonuc = sum(A) - min(A)
    
    sys.stdout.write(str(sonuc) + '\n')

if __name__ == '__main__':
    solve()