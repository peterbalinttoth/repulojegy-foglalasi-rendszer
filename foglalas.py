from datetime import datetime

from exceptions import (
    ErvenytelenAdatHiba,
    ErvenytelenDatumHiba
)


class JegyFoglalas:

    foglalas_szamlalo = 1

    def __init__(self, utas_nev, jarat, datum):

        if not utas_nev:
            raise ErvenytelenAdatHiba(
                "Az utas neve nem lehet üres!"
            )

        try:
            datetime.strptime(datum, "%Y-%m-%d")

        except ValueError:
            raise ErvenytelenDatumHiba(
                "Hibás dátumformátum! (YYYY-MM-DD)"
            )

        self.__foglalas_id = (
            JegyFoglalas.foglalas_szamlalo
        )

        JegyFoglalas.foglalas_szamlalo += 1

        self.__utas_nev = utas_nev
        self.__jarat = jarat
        self.__datum = datum

    # Getterek

    def get_foglalas_id(self):
        return self.__foglalas_id

    def get_utas_nev(self):
        return self.__utas_nev

    def get_jarat(self):
        return self.__jarat

    def get_datum(self):
        return self.__datum

    def __str__(self):

        return (
            f"Foglalás ID: {self.__foglalas_id} | "
            f"Utas: {self.__utas_nev} | "
            f"Járat: {self.__jarat.get_jaratszam()} | "
            f"Célállomás: {self.__jarat.get_celallomas()} | "
            f"Dátum: {self.__datum}"
        )