sekwencja = 'ATGCCGTTAGCATGA' #Definiujemy zmienną sekwencja
liczba_nukleotydów = 15 #Definiujemy zmienną liczba_nukleotydów
liczba_aminokwasów = 5 #Definiujemy zmienną liczba_aminokwasów
zawartosc_gc = 46.7
print('Otrzymana sekwencja:', sekwencja, 'składa się z:', liczba_nukleotydów, 'nukleotydów, więc koduje:', liczba_aminokwasów, 'aminokwasów.')
print('Zawartość par GC w sekwencji wynosi:', zawartosc_gc, '%') #wyświetlamy zawartość GC
print(type(sekwencja), type(liczba_nukleotydów), type(liczba_aminokwasów), type(zawartosc_gc)) #wyświetlamy typy zmiennych)
    
