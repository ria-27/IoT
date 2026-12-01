#program to Blink LEd 5 times which is connected at D0 in MCU
from gpio import*
from time import*
pinMode(0,OUTPUT) #output bc LED is an actuator
i=0
while i<5:       
	digitalWrite(0,LOW)  
	delay(1000)          
	digitalWrite(0,HIGH)
	delay(1000)
	i=i+1
