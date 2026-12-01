#prgm to interface LCD with Microcontroller(MCU)
from gpio import*
from time import*
customWrite(0,"Up Counter")
i=0
while i<=10:
	delay(1000)
	customWrite(0,i) #displays each value counting to 10
	i=i+1

