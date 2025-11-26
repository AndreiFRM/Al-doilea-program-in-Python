while True:
    print("\n=== Calculator Simplu ===")
    print("1. Adunare")
    print("2. Scadere")
    print("3. Inmultire")
    print("4. Impartire")
    print("5. Ridicare la putere")
    print("0. Iesire")

    optiune = input("Alege o optiune (0-5): ")

    if optiune == "0":
        print("La revedere!")
        break

    a = float(input("Introdu primul numar: "))
    b = float(input("Introdu al doilea numar: "))

    if optiune == "1":
        rezultat = a + b
        print(f"Rezultatul adunarii este: {rezultat}")
    elif optiune == "2":
        print("Rezultatul scaderii este:", a - b)
    elif optiune == "3":
        print("Rezultatul inmultirii este:", a * b)
    elif optiune == "4":
        if b != 0:
            print("Rezultatul impartirii este:", a / b)
        else:
            print("Eroare: Impartirea la zero nu este permisa.")
    elif optiune == "5":
        print("Rezultatul ridicarii la putere este:", a ** b)
    else:
        print("Optiune invalida. Te rog sa alegi o optiune valida.")
