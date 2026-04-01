class BMW():
    def headquarter(self):
        print('Headquarter of BMW is situated in Germany')
    def type(self):
        print('BMW is a German manufacturer of premium and luxury vehicles.')
class Ferrari():
    def headquarter(self):
        print('Headquarter of Ferrari is in Italy')
    def type(self):
        print('Ferrari is an Italian luxury sports car manufacturer')
obj_bmw=BMW()
obj_fera=Ferrari()
for country in (obj_fera,obj_bmw):
    country.headquarter()
    country.type()