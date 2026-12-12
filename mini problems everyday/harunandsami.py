""" Harun and Sami are very good friends. They play a game for N rounds. 
In each round, Harun or Sami wins. In other words, a round never ends in a draw. To win the game, you need to win more rounds than your opponent.
Unfortunately, they only remember the result of the first K rounds. 
Also, both of them claim to have won the game. 
Therefore, you need to determine if anyone has definitely won the game or not by considering the first K rounds.
"""

def solve():
    # İlk satırdan N ve K'yi tam sayı olarak al
    N, K = map(int, input().split())
    
    # İkinci satırdan maç sonuçları metnini al (Örn: "HSHHH")
    sonuclar = input().strip()
    
    H = 0
    S = 0
    
    # String'in karakterleri üzerinde doğrudan gezebilirsin
    for harf in sonuclar:
        if harf == 'H':
            H += 1
        else:
            S += 1
            
    kalan_tur = N - K
    fark = abs(H - S)
    
    # Kalan turların tamamını gerideki kişi alsa bile yetişebiliyor veya berabere kalabiliyorsa:
    if fark <= kalan_tur:
        print("Cilek")
    elif H > S:
        print("Harun")
    else:
        print("Sami")

if __name__ == '__main__':
    solve()