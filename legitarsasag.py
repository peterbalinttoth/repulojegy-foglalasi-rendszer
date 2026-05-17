from foglalas import JegyFoglalas

from exceptions import (
    JaratNemTalalhatoHiba,
    FoglalasNemTalalhatoHiba
)


class LegiTarsasag:

    def __init__(self, nev):

        self.__nev = nev
        self.__jaratok = []
        self.__foglalasok = []

    # Getter

    def get_nev(self):
        return self.__nev

    def get_jaratok(self):
        return self.__jaratok

    def get_foglalasok(self):
        return self.__foglalasok

    # Járat hozzáadás

    def jarat_hozzaadas(self, jarat):

        self.__jaratok.append(jarat)

    # Foglalás létrehozás

    def foglalas_letrehozas(
        self,
        utas_nev,
        jaratszam,
        datum
    ):

        for jarat in self.__jaratok:

            if (
                jarat.get_jaratszam()
                ==
                jaratszam
            ):

                uj_foglalas = JegyFoglalas(
                    utas_nev,
                    jarat,
                    datum
                )

                self.__foglalasok.append(
                    uj_foglalas
                )

                return uj_foglalas

        raise JaratNemTalalhatoHiba(
            "Nincs ilyen járat!"
        )

    # Foglalás lemondás

    def foglalas_lemondas(
        self,
        foglalas_id
    ):

        for foglalas in self.__foglalasok:

            if (
                foglalas.get_foglalas_id()
                ==
                foglalas_id
            ):

                self.__foglalasok.remove(
                    foglalas
                )

                return

        raise FoglalasNemTalalhatoHiba(
            "Nincs ilyen foglalás!"
        )

    # Járatok listázása

    def jaratok_listazasa(self):

        if not self.__jaratok:

            print("Nincsenek járatok.")
            return

        for jarat in self.__jaratok:

            print(jarat)

    # Foglalások listázása

    def foglalasok_listazasa(self):

        if not self.__foglalasok:

            print("Nincsenek foglalások.")
            return

        for foglalas in self.__foglalasok:

            print(foglalas)