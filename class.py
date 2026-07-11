class DaneshAmoz:
    def __init__(self, esm):
        self.esm = esm
        self.nomarat =[]

    def nomre_ezafe_kon(self, nomre):
        self.nomarat.append(nomre)

    def miangin_nomarat(self):
        return sum(self.nomarat) / len(self.nomarat)

# تست
ali = DaneshAmoz("علی")
ali.nomre_ezafe_kon(18)
ali.nomre_ezafe_kon(15)
print(ali.miangin_nomarat())  # باید بشه: 16.5