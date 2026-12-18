#funkcja przyjmująca argumenty w postaci sekwencji oraz dwóch nie obligatoryjnych w postaci masy i punktu izoelektrycznego
def charakterystyka_białka(sekwencja, masa=None, punkt_izoelektryczny=None):
    wynik = (f"Sekwencja podanego białka to: {sekwencja}")
    if masa:
        wynik += f", Jego masa to {masa} Da"
    if punkt_izoelektryczny:
        wynik += f", jego punkt_izoelektryczny to {punkt_izoelektryczny}"
    return wynik
print(charakterystyka_białka("ATGTGA", masa = 10, punkt_izoelektryczny = 3.1))

# funkcja przyjmująca dowolną liczbę argumentów
def sumuj_cechy_białek(**cechy):
    masy = [ w for k, w in cechy.items() if k.startswith("masa")] #wykorzystałem list comprehension, w - wartosci, k - klucze
    pI = [ w for k, w in cechy.items() if k.startswith("pI")]

    suma_mas = sum(masy)
    srednia_pI = sum(pI) / len(pI)
    return suma_mas, srednia_pI

suma_mas, srednia_pI = sumuj_cechy_białek(masa1 = 66.5, masa2 = 14.3, masa3 = 24.5, pI = 4.9, pI2 = 10.4)
print(f"Suma mas wynosi: {suma_mas:.1f} a średnia puntów izoelektrycznych równa się {srednia_pI:.2f}") #skróciłem wyniki do jednego i dwóch miejsc po przecinku