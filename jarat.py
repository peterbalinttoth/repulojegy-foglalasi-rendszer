from abc import ABC, abstractmethod

from exceptions import ErvenytelenAdatHiba


class Jarat(ABC):

    def __init__(self, jaratszam, celallomas, jegyar):

        if not jaratszam:
            raise ErvenytelenAdatHiba(
                "A járatszám nem lehet üres!"
            )

        if not celallomas:
            raise ErvenytelenAdatHiba(
                "A célállomás nem lehet üres!"
            )

        if jegyar <= 0:
            raise ErvenytelenAdatHiba(
                "A jegyárnak pozitívnak kell lennie!"
            )

        self.__jaratszam = jaratszam
        self.__celallomas = celallomas
        self.__jegyar = jegyar

    # Getterek

    def get_jaratszam(self):
        return self.__jaratszam

    def get_celallomas(self):
        return self.__celallomas

    def get_jegyar(self):
        return self.__jegyar

    # Setter

    def set_jegyar(self, uj_ar):

        if uj_ar <= 0:
            raise ErvenytelenAdatHiba(
                "A jegyárnak pozitívnak kell lennie!"
            )

        self.__jegyar = uj_ar

    @abstractmethod
    def jarat_tipus(self):
        pass

    def __str__(self):

        return (
            f"{self.__jaratszam} | "
            f"{self.__celallomas} | "
            f"{self.__jegyar} Ft | "
            f"{self.jarat_tipus()}"
        )


class BelfoldiJarat(Jarat):

    def jarat_tipus(self):
        return "Belföldi"


class NemzetkoziJarat(Jarat):

    def jarat_tipus(self):
        return "Nemzetközi"
    