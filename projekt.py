from random import * 

# Wczytywanie plików 
baza_ksiazek = []
baza_filmow = []
baza_gier = []

with open('baza_ksiazek.txt', 'r', encoding = 'UTF-8') as f:
    plik = f.readlines()
    
    for i in range(len(plik)):
        linia = plik[i].strip().split(';')
        baza_ksiazek.append(linia)

with open('baza_filmow.txt', 'r', encoding = 'UTF-8') as f:
    plik = f.readlines()
    
    for i in range(len(plik)):
        linia = plik[i].strip().split(';')
        baza_filmow.append(linia)

with open('baza_gier.txt', 'r', encoding = 'UTF-8') as f:
    plik = f.readlines()
    
    for i in range(len(plik)):
        linia = plik[i].strip().split(';')
        baza_gier.append(linia)


# Dodawanie reszty zmiennych
for i in range(len(baza_filmow)):
    baza_filmow[i].append('Brak')
    baza_filmow[i].append(0)

for i in range(len(baza_ksiazek)):
    baza_ksiazek[i].append('Brak')
    baza_ksiazek[i].append(0)

for i in range(len(baza_gier)):
    baza_gier[i].append('Brak')
    baza_gier[i].append(0)

print(baza_filmow)


# Klasa biblioteki
class Biblioteka:
    def __init__(self, ksiazki, filmy, gry):
        self.ksiazki = ksiazki
        self.filmy = filmy
        self.gry = gry


    # Wyswietlanie kategorii i całości
    def wyswietl_ksiazki(self):
        print('Tytuł | Autor | Kategorie')
        for indeks, (tytul, autor, kategorie) in enumerate(self.ksiazki, start = 1):
            print(f'{indeks}. {tytul} | {autor} | {kategorie}')
        print()

    def wyswietl_filmy(self):
        print('Tytuł | Autor | Kategorie')
        for indeks, (tytul, autor, kategorie) in enumerate(self.filmy, start = 1):
            print(f'{indeks}. {tytul} | {autor} | {kategorie}')
        print()

    def wyswietl_gry(self):
        print('Tytuł | Studio | Kategorie')
        for indeks, (tytul, studio, kategorie) in enumerate(self.gry, start = 1):
            print(f'{indeks}. {tytul} | {studio} | {kategorie}')
        print()

    def wyswietl_calosc(self):
        print('--- Książki ---\nTytuł | Autor | Kategorie')
        for indeks, (tytul, autor, kategorie) in enumerate(self.ksiazki, start = 1):
            print(f'{indeks}. {tytul} | {autor} | {kategorie}')

        print()
        print('--- Filmy ---\nTytuł | Autor | Kategorie')
        for indeks, (tytul, autor, kategorie) in enumerate(self.filmy, start = 1):
            print(f'{indeks}. {tytul} | {autor} | {kategorie}')

        print()
        print('--- Gry ---\nTytuł | Studio | Kategorie')
        for indeks, (tytul, studio, kategorie) in enumerate(self.gry, start = 1):
            print(f'{indeks}. {tytul} | {studio} | {kategorie}')
        print()


    # Rekomendacja losowa i poprzez filtrowanie
    def losowa_rekomendacja(self):
        wybor = input('Wybierz kategorię (książka/film/gra): ')
        wybor = wybor.lower()

        while wybor not in ['książka', 'ksiazka', 'film', 'gra']:
            wybor = input('Wybierz odpowiednią kategorię: ')
            wybor = wybor.lower()

        if wybor == 'książka' or wybor == 'ksiazka':
            return self.ksiazki[randint(0, len(self.ksiazki) - 1)]

        elif wybor == 'film':
            return self.filmy[randint(0, len(self.filmy) - 1)]

        else:
            return self.gry[randint(0, len(self.gry) - 1)]

    def filtrowana_rekomendacja(self):
        kategorie = []

        # wybor ksiazka/film/gra
        wybor = input('Wybierz rodzaj (książka/film/gra): ')
        wybor = wybor.lower()
        
        while wybor not in ['książka', 'ksiazka', 'film', 'gra']:
            wybor = input('Wybierz odpowiedni rodzaj: ')
            wybor = wybor.lower()

        # książka
        if wybor == 'ksiazka' or wybor == 'książka':
            for i in range(len(self.ksiazki)):
                if self.ksiazki[i][2] not in kategorie:
                    kategorie.append(self.ksiazki[i][2])

            print('\nDostępne kategorie:')
            for kategoria in sorted(kategorie):
                print(kategoria)

            typ = input('\nPodaj kategorię: ')
            typ = typ.capitalize()
            
            while typ not in kategorie:
                typ = input('Podaj kategorię z listy: ')
                typ = typ.capitalize()

            for i in range(len(self.ksiazki)):
                if typ == self.ksiazki[i][2]:
                    print(self.ksiazki[i])

        # film
        elif wybor == 'film':
            for i in range(len(self.filmy)):
                if self.filmy[i][2] not in kategorie:
                    kategorie.append(self.filmy[i][2])

            print('\nDostępne kategorie:')
            for kategoria in sorted(kategorie):
                print(kategoria)

            typ = input('\nPodaj kategorię: ')
            typ = typ.capitalize()
            
            while typ not in kategorie:
                typ = input('Podaj kategorię z listy: ')
                typ = typ.capitalize()
            
            for i in range(len(self.filmy)):
                if typ == self.filmy[i][2]:
                    print(self.filmy[i])

        # gra
        else:
            for i in range(len(self.gry)):
                if self.gry[i][2] not in kategorie:
                    kategorie.append(self.gry[i][2])

            print('\nDostępne kategorie:')
            for kategoria in sorted(kategorie):
                print(kategoria)

            typ = input('\nPodaj kategorię: ')
            typ = typ.capitalize()
            
            while typ not in kategorie:
                typ = input('Podaj kategorię z listy: ')
                typ = typ.capitalize()
            
            for i in range(len(self.gry)):
                if typ == self.gry[i][2]:
                    print(self.gry[i])


    # Dodawanie i usuwanie pozycji
    def dodaj_tytul(self):
        typ = input('Wybierz rodzaj (książka/film/gra): ')

        while typ not in ['książka', 'ksiazka', 'film', 'gra']:
            typ = input('Wybierz odpowiedni rodzaj: ')

        tytul = input('Podaj tytuł: ')
        autor = input('Podaj autoria/studio: ')
        kategorie = []
        start = True

        while start:
            kategoria = input('Podaj kategorię: ')
            kategorie.append(kategoria)

            stop = input('Czy podano wszytkie kategorie (tak/nie)? ')
            stop.lower()

            if stop == 'tak':
                start = False
            else: 
                pass

        if typ in ['ksiazka', 'książka']:
            self.ksiazki.append([tytul, autor, ' '.join(kategorie)])

        elif typ == 'film':
            self.filmy.append([tytul, autor, ' '.join(kategorie)])

        else:
            self.gry.append([tytul, autor, ' '.join(kategorie)])


    def usun_tytul(self):
        pass


# Panel użytkownika
x = Biblioteka(baza_ksiazek, baza_filmow, baza_gier)
x.dodaj_tytul()
x.wyswietl_gry()

'''nazwy_akcji = ['Wyświetl całą bazę', 'Wyświetl bazę książek', 'Wyświetl bazę filmów', 
    'Wyświetl bazę gier', 'Dodaj pozycję', 'Usuń pozycję (poprzez tytuł)', 'Wyświetl losową rekomendację',
    'Wyświetl tytuły z podanymi kategoriami', 'Dodaj ocenę', 'Zmień status']

akcje = {1: x.wyswietl_calosc(),
        2: x.wyswietl_ksiazki(),
        3: x.wyswietl_filmy(),
        4: x.wyswietl_gry()}

print('Dostępne akcje:')
for indeks, nazwa in enumerate(nazwy_akcji, start = 1):
    print(indeks, nazwy_akcji[indeks - 1])
print()

akcja = 0
stop = ''

while stop != 'tak':
    akcja = int(input('Wybierz akcję podając numer od 1 do 10: '))

    while akcja not in [i for i in range(1, 11)]:
        akcja = int(input('Wybierz akcję z podanego zakresu (1-10): '))

    print(akcje[akcja])
    print()

    stop = input('Czy zakończyć program? (tak/nie): ')
    stop = stop.lower()
    print()'''




