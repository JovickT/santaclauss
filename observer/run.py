from elf import Elf
from workshop import Workshop

# Utilisation
workshop = Workshop()
elf1 = Elf("Kalash")
elf2 = Elf("Gradur")
elf3 = Elf("Niska")

workshop.register(elf1)
workshop.register(elf2)
workshop.register(elf3)
workshop.notify("New toy order received!")

