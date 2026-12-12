## New stickers have arrived at inzva Sanctuary. But not enough stickers for every participant. So, Havva decides to ask a question to participants and give a sticker for the right answer. Havva gives the number  N to participants and asks them to multiply all the digits except zeros. Then asks them to apply the same operation to the result, until only one digit left. The right answer is just that number. Yasin really wants those stickers, can you help Yasin to get a sticker?

## 1<=N<=10^18 örn: 1234= 1*2*3*4= 24= 2*4=8

def solve():
    N = input().strip()
    if not N:
        return
    
    while len(N) > 1:
        carpim = 1
        
        for rakam in N:
            if rakam != '0':
                carpim *= int(rakam)
        N = str(carpim)
            
    print(N)
    
if __name__ == '__main__':
    solve()