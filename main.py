from jarat import (
    BelfoldiJarat,
    NemzetkoziJarat
)

from legitarsasag import LegiTarsasag

from exceptions import (
    JaratNemTalalhatoHiba,
    FoglalasNemTalalhatoHiba,
    ErvenytelenDatumHiba,
    ErvenytelenAdatHiba
)


def adatok_betoltese():

    legitarsasag = LegiTarsasag(
        "Python Airlines"
    )

    # Járatok

    j1 = BelfoldiJarat(
        "B101",
        "Debrecen",
        15000
    )

    j2 = BelfoldiJarat(
        "B202",
        "Pécs",
        12000
    )

    j3 = NemzetkoziJarat(
        "N303",
        "London",
        75000
    )

    legitarsasag.jarat_hozzaadas(j1)
    legitarsasag.jarat_hozzaadas(j2)
    legitarsasag.jarat_hozzaadas(j3)

    # Előre betöltött foglalások

    legitarsasag.foglalas_letrehozas(
        "Kiss Péter",
        "B101",
        "2026-05-24"
    )

    legitarsasag.foglalas_letrehozas(
        "Nagy Anna",
        "B202",
        "2026-05-25"
    )

    legitarsasag.foglalas_letrehozas(
        "Szabó Béla",
        "N303",
        "2026-05-26"
    )

    legitarsasag.foglalas_letrehozas(
        "Tóth Júlia",
        "B101",
        "2026-05-27"
    )

    legitarsasag.foglalas_letrehozas(
        "Varga László",
        "N303",
        "2026-05-28"
    )

    legitarsasag.foglalas_letrehozas(
        "Molnár Erika",
        "B202",
        "2026-05-29"
    )

    return legitarsasag


def menu():

    legitarsasag = adatok_betoltese()

    while True:

        print("\n==============================")
        print("REPÜLŐJEGY FOGLALÁSI RENDSZER")
        print("==============================")

        print("1 - Járatok listázása")
        print("2 - Jegy foglalása")
        print("3 - Foglalás lemondása")
        print("4 - Foglalások listázása")
        print("0 - Kilépés")

        valasztas = input(
            "\nVálassz menüpontot: "
        )

        try:

            # Járatok listázása

            if valasztas == "1":

                print("\nJÁRATOK:\n")

                legitarsasag.jaratok_listazasa()

            # Jegy foglalása

            elif valasztas == "2":

                nev = input(
                    "Add meg az utas nevét: "
                )

                jaratszam = input(
                    "Add meg a járatszámot: "
                )

                datum = input(
                    "Add meg a dátumot (YYYY-MM-DD): "
                )

                uj_foglalas = (
                    legitarsasag.foglalas_letrehozas(
                        nev,
                        jaratszam,
                        datum
                    )
                )

                print("\nSikeres foglalás!")

                print(uj_foglalas)

            # Foglalás lemondása

            elif valasztas == "3":

                foglalas_id = int(
                    input(
                        "Add meg a foglalás ID-t: "
                    )
                )

                legitarsasag.foglalas_lemondas(
                    foglalas_id
                )

                print(
                    "\nFoglalás sikeresen törölve!"
                )

            # Foglalások listázása

            elif valasztas == "4":

                print("\nFOGLALÁSOK:\n")

                legitarsasag.foglalasok_listazasa()

            # Kilépés

            elif valasztas == "0":

                print("\nKilépés...")
                break

            else:

                print(
                    "\nÉrvénytelen menüpont!"
                )

        except (
            JaratNemTalalhatoHiba,
            FoglalasNemTalalhatoHiba,
            ErvenytelenDatumHiba,
            ErvenytelenAdatHiba,
            ValueError
        ) as hiba:

            print(f"\nHIBA: {hiba}")


menu()