sekwencja1, sekwencja2 = "ATGCGTTAA", "AGTGCACAA"
polaczona_sekwencja = sekwencja1 + sekwencja2
fragment1 = polaczona_sekwencja [5:15]
metoda1 = fragment1.replace("T", "U")
metoda2 = metoda1.count("U")
opis = f"Wycięty fragment sekwencji DNA:\n-{fragment1}\npo zamianie T na U:\n-{metoda1}\nzawiera:\n-{metoda2}\nnukleotydy Uracyl"
print(opis)