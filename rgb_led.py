#prgm to run red, green, blue light

from gpio import*
from time import*
pinMode(0,OUTPUT)    #output bc LED is an actuator
i=0
while True:          #runs infinite times
	analogWrite(0,1023)  
	analogWrite(1,0)
	analogWrite(2,0)
	delay(1000)
	analogWrite(0,0)
	analogWrite(1,1023)
	analogWrite(2,0)
	delay(1000)
	analogWrite(0,0)
	analogWrite(1,0)
	analogWrite(2,1023)
	delay(1000)
