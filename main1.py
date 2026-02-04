class person:
    def __init__(self,name,idNumber):
        self.name = name
        self.idNumber = idNumber

    def display(self):
        print(self.name)     
        print(self.idNumber)

class employ(person):
    def __init__(self , name , idNumber,slary,post):
        self.slary = slary
        self.post = post

        person.__init__(self,name,idNumber)
a = employ ("rahul",886012,200000,"intern")
a.display()