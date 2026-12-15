from abc import ABC, abstractmethod

# Template Method
class Juice(ABC):
    def makeJuice(self):
        self.peelFruit()
        self.prepareFruit()
        self.addCondiments()
        self.grind()
        self.pourJuice()

    @abstractmethod
    def peelFruit(self):
        pass

    @abstractmethod
    def prepareFruit(self):
        pass

    def addCondiments(self):
        print('Adding milk and sugar')

    def grind(self):
        print('Grinding the mixture')

    def pourJuice(self):
        print('Pouring juice into a cup')

class AppleJuice(Juice):
    def peelFruit(self):
        print('Peeling the apple')

    def prepareFruit(self):
        print('Cutting apple into pieces')

class OrangeJuice(Juice):
    def peelFruit(self):
        print('Peeling the orange')

    def prepareFruit(self):
        print('Dividing orange into slices')

# Factory Method
class JuiceFactory(ABC):
    @abstractmethod
    def createJuice(self) -> Juice:
        pass

class AppleJuiceFactory(JuiceFactory):
    def createJuice(self) -> Juice:
        return AppleJuice()

class OrangeJuiceFactory(JuiceFactory):
    def createJuice(self) -> Juice:
        return OrangeJuice()

# Client
class Grinder:
    def prepareJuice(self, factory: JuiceFactory):
        juice = factory.createJuice()
        juice.makeJuice()

def main():
    grinder = Grinder()
    print('=== Apple Juice ===')
    grinder.prepareJuice(AppleJuiceFactory())
    print('\n=== Orange Juice ===')
    grinder.prepareJuice(OrangeJuiceFactory())

if __name__ == '__main__':
    main()
