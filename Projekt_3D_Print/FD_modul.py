
class FD_Nyomtatas:
    def __init__(self, nev, darab, ar, gramm, meter, ido, teljesitmeny, aram_ar):
        self.nev = nev
        self.darab = darab
        self.ar = ar
        self.gramm = gramm
        self.meter = meter
        self.ido = ido
        self.teljesitmeny = teljesitmeny
        self.aram_ar = aram_ar

    def szamitas(self):
        return FD_koltseg_szamitas(
            self.darab,
            self.ar,
            self.gramm,
            self.meter,
            self.ido,
            self.teljesitmeny,
            self.aram_ar
        )


def FD_koltseg_szamitas(darab, ar, gramm, meter, ido, teljesitmeny, aram_ar):
    anyag_db = gramm / darab / 1000 * ar
    aram_db = ido / darab * teljesitmeny / 1000
    rezsi_db = aram_db * aram_ar
    teljes_db = anyag_db + rezsi_db

    anyag_osszes = gramm / 1000 * ar
    aram_osszes = ido * teljesitmeny / 1000
    rezsi_osszes = aram_osszes * aram_ar
    teljes_osszes = anyag_osszes + rezsi_osszes

    return {
        "gramm_db": gramm / darab,
        "meter_db": meter / darab,
        "ido_db": ido / darab,
        "perc_db": ido / darab * 60,
        "anyag_db": anyag_db,
        "aram_db": aram_db,
        "rezsi_db": rezsi_db,
        "teljes_db": teljes_db,
        "anyag_osszes": anyag_osszes,
        "aram_osszes": aram_osszes,
        "rezsi_osszes": rezsi_osszes,
        "teljes_osszes": teljes_osszes
    }
