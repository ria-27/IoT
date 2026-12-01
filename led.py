#program to Blink LED which is connected at D0 in MCU
from gpio import*
from time import*
pinMode(0,OUTPUT)# output bc LED is an actuator
pinMode(1,OUTPUT)
pinMode(2,OUTPUT) #D2
i=0
while True:        #runs infinite times
	digitalWrite(0,LOW)   # digital bc LED is digital device ... Wrtie bc we write values to an actuator   ( Parameters are- pin number and value that u are writing)
	delay(1000)           #1000ms (1sec)----telling it to turn off for 1 sec
	digitalWrite(0,HIGH)
	delay(1000)
	digitalWrite(1,LOW)   
	delay(1000)           
	digitalWrite(1,HIGH)
	delay(1000)
	digitalWrite(2,LOW)   
	delay(1000)           
	digitalWrite(2,HIGH)
	delay(1000)
	

	
	
