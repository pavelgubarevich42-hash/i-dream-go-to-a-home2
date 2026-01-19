class Home:
    def __init__(self, name):
        self.name = name

    def sleep(self, sim):
        print(f"{sim.name} спит в доме {self.name}")
        sim.energe += 20

    def relax(self, sim):
        print(f"{sim.name} отдыхает в доме {self.name}")
        sim.energe += 10

class Job:
    def __init__(self, title, salary):
        self.title = title
        self.salary = salary

    def work(self, sim):
        print(f"{sim.name} работает как {self.title}")
        sim.money += self.salary
        sim.energe -= 15

    def bedni(self, name):
        if sim.money <= 0:
            print(f"{sim.name} без денег")
        else:
            print(f"{sim.name} с деньгами")

class Sim:
    def __init__(self, name, home, job):
        self.name = name
        self.energe = 50
        self.money = 100
        self.home = home
        self.job = job

    def eat(self):
        print(f"{self.name} ест")
        self.energe += 10
        self.money -= 5

    def show_status(self):
        print("------")
        print(f"Имя: {self.name}")
        print(f"Энергия: {self.energe}")
        print(f"Деньги: {self.money}")

    def domer(self, name):
        if self.energe <= 0:
            print(f"{sim.name} устал")
        else:
            print(f"{sim.name} бодрый")

home = Home("мусорка")
job = Job("Програмист", 50)

sim = Sim("Гейб", home, job)

sim.show_status()
sim.job.work(sim)
sim.home.sleep(sim)
sim.home.relax(sim)
sim.eat()
sim.domer(sim)
sim.bedni(sim)
sim.show_status()
