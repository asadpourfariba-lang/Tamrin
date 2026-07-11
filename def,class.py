
def variz(mojoodi, meghdar):
    return mojoodi+ meghdar
def bardasht(mojoodi, meghdar):
    if meghdar > mojoodi:
        print("موجودی کافی نیست!")
        return mojoodi
    return mojoodi - meghdar

#استفاده
mojoodi_ali = 1000
mojoodi_ali = variz(mojoodi_ali, 500)
print(mojoodi_ali)
#1500
mojoodi_ali = bardasht(mojoodi_ali, 200)
print(mojoodi_ali)
#1300 


class HesabBanki:
    def __init__(self, sahab, mojoodi_avalie):
        self.sahab = sahab
        self.mojoodi = mojoodi_avalie
    def variz(self, meghdar):
        #اینجا مقدار"meghdar" رو به self.mojoodi اضافه کن
        ...
    def bardasht(self, meghdar):
        #اینجا چک کن اگه meghdar از self,mojoodi بیشتر بود
        #پیام"موجودی کافی نیست" چاپ بشه
        #وگرنه meghdar از self.mojoodi کم بشه
        ...
    def namayesh_mojoodi(self):
        print(f"{self.sahab}:{self.mojoodi} تومان")
        
    