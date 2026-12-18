class Extragalactic():
    def __init__(self, color, size, galaxy):
        self.color = color
        self.size = size
        self.galaxy = galaxy
    def display(self):
        print(self.color, self.size, self.galaxy)

class M51_ULS_1B(Extragalactic):
    def __init__(self, color, size, galaxy, discoverer, star, system):
        self.discoverer = discoverer
        self.star = star
        self.system = system
        Extragalactic.__init__(self, discoverer, star, system)
Obj = M51_ULS_1B("Blue", "20,750 km", "Whirpool Galaxy", "Rosanne Di Stefano", "M51-ULS-1", "X-ray binary system")
Obj.display()