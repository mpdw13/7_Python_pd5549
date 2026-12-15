#określenie zbioru i słownika
zbiór = {"Włochy", "Japonia", "Egipt", "Indonezja", "Brazylia", "Meksyk"}
słownik = {"TP53": "koduje biało p53", "INS": "reguluje poziom cukru", "HBB": "koduje hemoglobinę"}

#dodanie elementu do zbioru
zbiór.add("Polska")
słownik["BRCA1"] = "koduje białko BRCA1"

#sprawdzenie obecności określonych elementów w zbiorze
if "Brazylia" in zbiór:
    print("Brazylia jest w zbiorze")
if "TP53" in słownik:
    print("TP53 jest w słowniku")

#usunięcie elementu zbioru
zbiór.remove("Egipt")

#wyświetlenie kluczy i wartości w słowniku
for klucz, wartość in słownik.items():
    print(f"{klucz}-{wartość}")

#sprawdzenie długości zbioru
if len(zbiór) > 3:
    print("Zbiór posiada więcej niż 3 elementy")
else:
    print("Zbiór posiada mniej niż 3 elementy")  

#sprawdzanie czy określony klucz znajduje się w słowniku
if "HBB" in słownik:
    print("HBB jest w słowniku")

#łączenie zbiorów
zbiór2 = {"Warszawa", "Berlin", "Tokio", "Brasilia"}
połączenie = zbiór.union(zbiór2)

#szukając sposobu na pozbycie się spacji od nowej linii znalazłem opcję argumentu sep i ustawiłem pusty ciąg znaków 
print(zbiór,"\n",połączenie,sep="")
print(słownik)