import time
from textblob import TextBlob

def main():
    print("=========================================")
    print("  PROGRAM ANALISIS SENTIMEN (TEXTBLOB)")
    print("=========================================")

    daftar_kalimat = [
        "This is the best day of my life, absolutely fantastic!",
        "I hate the new update, it is so buggy and slow.",
        "The food was okay, nothing special but not bad.",
        "I am extremely disappointed with the product quality.",
        "What a wonderful experience, highly recommended!",
        "The customer service was terrible and rude.",
        "I feel so happy and energetic today.",
        "This movie is completely boring and a waste of time.",
        "Amazing performance by the whole team, great job!",
        "I am not sure how I feel about this situation."
    ]

    total_positif = 0
    total_negatif = 0
    total_netral = 0

    print("Menganalisis 10 kalimat...\n")
    time.sleep(1)

    for i, kalimat in enumerate(daftar_kalimat, 1):
        analisis = TextBlob(kalimat)
        skor = analisis.sentiment.polarity
        
        if skor > 0:
            sentimen = "POSITIF"
            total_positif += 1
        elif skor < 0:
            sentimen = "NEGATIF"
            total_negatif += 1
        else:
            sentimen = "NETRAL"
            total_netral += 1
            
        print("Kalimat " + str(i) + ": " + kalimat)
        print("Status   : " + sentimen + " (Skor Polarity: " + str(round(skor, 2)) + ")")
        print("-" * 50)
        
    print("\n=========================================")
    print("           KESIMPULAN ANALISIS")
    print("=========================================")
    print("Total Kalimat Positif : " + str(total_positif))
    print("Total Kalimat Negatif : " + str(total_negatif))
    print("Total Kalimat Netral  : " + str(total_netral))
    print("=========================================")

if __name__ == "__main__":
    main()
