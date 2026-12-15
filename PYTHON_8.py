#utworzenie listy i krotki
sekwencja= ['A', 'T', 'G', 'C', 'A', 'T', 'G', 'G']
krotka = ('Adenina', 'Tymina', 'Cytozyna', 'Guanina')
pierwsza_wartosc_listy = sekwencja[0]
ostatnia_wartosc_listy = sekwencja[-1]
pierwsza_wartosc_tuple = krotka[0]
ostatnia_wartosc_tuple = krotka[-1]
print(pierwsza_wartosc_listy, ostatnia_wartosc_listy, pierwsza_wartosc_tuple, ostatnia_wartosc_tuple)

#Modyfikacja listy oraz dodanie wartości na jej końcu
sekwencja.insert(5, 'C')
for i, litera in enumerate(sekwencja):
    if litera == 'T':
        sekwencja[i] = 'U'
sekwencja.append('A')

#iteracja po elementach listy i krotki
for i in range(len(sekwencja)):
    print(sekwencja[i])
for i in range(len(krotka)):
    print(krotka[i])

#list_comprehension
nowa_lista = [litera for litera in sekwencja if litera in ['G', 'U']]
print(nowa_lista)

