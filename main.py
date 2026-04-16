# oopi_masalalarr

class Kitob:
    def __init__(self, nomi, mualif, sahifa_soni):
        self.nomi = nomi
        self.mualif = mualif
        self.sahiba_soni = sahifa_soni

    def info(self):
        print(f'nomi: {self.nomi}')
        print(f'mualif: {self.mualif}')
        print(f'sahiba_soni: {self.sahiba_soni}')


k1 = Kitob("O‘tkan kunlar", "Abdulla Qodiriy", 300)
k2 = Kitob("Alkimyogar", "Paulo Coelho", 200)
k1.info()
k2.info()



class Talaba:
    def __init__(self, ism, yosh, kurs):
        self.ism = ism
        self.yosh = yosh
        self.kurs = kurs

    def info(self):
        print(f'ismi: {self.ism}')
        print(f'yoshi: {self.yosh}')
        print(f'kurs: {self.kurs}')

k1 = Talaba("Ali", 20, 2)
k2 = Talaba("Vali", 22, 3)
k1.info()
k2.info()

