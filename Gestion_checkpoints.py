class Checkpoints :

    def __init__(self,x,y,length, teta, temps = 0):
        self.x = x
        self.y = y
        self.length = length
        self.teta = teta
        self.temps = temps

    def get_x(self):
        return self.x

    def get_y(self):
        return self.y

    def get_length(self):
        return self.length

    def get_temps(self):
        return self.temps

    def get_teta(self):
        return self.teta

    def set_temps(self,temps):
        self.temps = temps





