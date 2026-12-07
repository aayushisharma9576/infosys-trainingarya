#create ab object of "tarzan" object and display its info function using dif_info() function
class human():
    def __init__(self, name, age):
        self.name = name
        self.age = age

#method to dispaly the information oft he human
    def display_info(self):
        print("Name:", self.name)
        print("Age:", self.age)
tarzan = human("Tarzan", 30)
tarzan.display_info()

       
        