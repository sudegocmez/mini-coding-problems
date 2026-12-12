""" Two different elements (not necessarily different integers) in an array are considered soulmates if their sum is divisible by P
Given an array A consisting of n integers, can you determine whether there exist any soulmates?

P.S. You may try to make your solution pass with some small tweaks but we advise you not to do so (even if the test cases are hackable somehow). Have you ever heard about any powerful data structures?
"""


def solve():
    n, P = map(int, input().split())
    A = list(map(int, input().split()))
    
    gorulen_kalanlar = set()
    
    for x in A:
        kalan = x % P
        gereken = (P - kalan) % P
        
        if gereken in gorulen_kalanlar:
            print("Yes")
            return
            
        gorulen_kalanlar.add(kalan)
        
    print("No")

if __name__ == '__main__':
    solve()