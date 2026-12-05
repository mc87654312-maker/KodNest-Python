class Bags:
    def __init__(self, material, zip, pockets):
        self.material = material
        self.zip = zip
        self.pockets = pockets
reebok = Bags("leather", 2, 4) 
campus = Bags("polyster", 2, 3)  
print(reebok.material, reebok.zip, reebok.pockets)     
print(campus.material, campus.zip, campus.pockets)
