## MEME MAN PROBLEM
## HERHANGİ Bİ MERDİVENDEN X VE Y İLE GİDEREK KAÇ FARKLI YOL OLDUPUNU BULMAMIZ VE BUNLARI YAZDIRMAMIZ LAZIM
## O(N) N=Number of stairs && 1<=N<=21 && x!=y

import sys

def solve():
    # Girdileri okuyalım
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    n = int(input_data[0])
    x = int(input_data[1])
    y = int(input_data[2])
    
    # 0'dan N'e kadar tüm basamakları tutacak DP dizisi (Başlangıçta hepsi 0)
    dp = [0] * (n + 1)
    
    # 0. basamakta (başlangıç noktasında) olmanın 1 yolu vardır
    dp[0] = 1
    
    # 1'den N'e kadar tek geçişte (O(N)) hesaplama
    for i in range(1, n + 1):
        # Eğer x basamak geriden gelebiliyorsak
        if i - x >= 0:
            dp[i] += dp[i - x]
            
        # Eğer y basamak geriden gelebiliyorsak
        if i - y >= 0:
            dp[i] += dp[i - y]
            
    # N. basamağa ulaşma yollarının sayısını yazdır
    print(dp[n])

if __name__ == '__main__':
    solve()