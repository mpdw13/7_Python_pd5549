#wartości logiczne
czy_kodon_start_obecny = True
czy_kodon_stop_obecny = False
sekwencja = 'ATGCGTACGTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGC'
kodon_start = 'ATG'
kodon_stop = 'TAA' #Dla przykładu podałem jeden z trzech kodonów stop.
wynik1 = bool(sekwencja.startswith(kodon_start)) #pomyślałem że jeśli istnieje metoda endswith to analogicznie powinna istnieć metoda startswith.
wynik2 = bool(sekwencja.endswith(kodon_stop))
print(wynik1, wynik2)

#boolean
znaki = 'AAATTTCCCGGG'
liczba = 13
lista = ['A', 'C', 'T', 'G']
wynik3 = bool(znaki)
wynik4 = bool(liczba)
wynik5 = bool(lista)
print(wynik3, wynik4, wynik5)

#operatory arytmetyczne
Dodawanie = 5 + 6
Odejmowanie = 5 - 1
Modulo = 7 % 3
print(Dodawanie, Odejmowanie, Modulo)

#Operatory przypisania
Dodawanie += 1
Odejmowanie /= 2
Modulo *= 2
print(Dodawanie, Odejmowanie, Modulo)

#Operatory porównania 
porównanie = Dodawanie > Odejmowanie
porównanie2 = Dodawanie == Modulo 
porównanie3 = len(znaki) > len(sekwencja)
print(porównanie, porównanie2, porównanie3)




    
