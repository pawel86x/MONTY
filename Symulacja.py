import random

def symulacja_monty_hall():
    try:
        liczba_symulacji = int(input("Podaj liczbę symulacji: "))
    except ValueError:
        print("Podano nieprawidłową liczbę.")
        return

    wygrane_po_zmianie = 0
    wygrane_bez_zmiany = 0

    for i in range(1, liczba_symulacji + 1):
        bramki = [0, 0, 0]
        bramka_z_nagroda = random.randint(0, 2)
        bramki[bramka_z_nagroda] = 1

        wybor_gracza = random.randint(0, 2)

        # Prowadzący odsłania bramkę pustą
        mozliwe_do_otwarcia = [i for i in range(3) if i != wybor_gracza and bramki[i] == 0]
        otwarta_bramka = random.choice(mozliwe_do_otwarcia)

        # Zamiana wyboru na pozostałą bramkę
        bramka_po_zmianie = [i for i in range(3) if i != wybor_gracza and i != otwarta_bramka][0]

        # Czy zmiana prowadzi do wygranej?
        wynik = "wygranej" if bramki[bramka_po_zmianie] == 1 else "porażki"

        if wynik == "wygranej":
            wygrane_po_zmianie += 1
        if bramki[wybor_gracza] == 1:
            wygrane_bez_zmiany += 1

        print(f"{i:02d}. wybrana bramka: {wybor_gracza}, bramka z nagrodą: {bramka_z_nagroda}, odsłonięta bramka: {otwarta_bramka}, zamiana prowadzi do: {wynik}")

    print("\n=== PODSUMOWANIE ===")
    print(f"Zamiana dała wygraną w {wygrane_po_zmianie} z {liczba_symulacji} przypadków ({wygrane_po_zmianie / liczba_symulacji:.2%})")
    print(f"Pozostanie przy wyborze dało wygraną w {wygrane_bez_zmiany} z {liczba_symulacji} przypadków ({wygrane_bez_zmiany / liczba_symulacji:.2%})")

# Uruchomienie programu
symulacja_monty_hall()
