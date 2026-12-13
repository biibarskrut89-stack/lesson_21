class Employee:
    def work(self):
        print("работаю.")
class Manager(Employee):
    def meet(self):
        print("провожу встречу")
manager = Manager()
manager.work()
manager.meet()