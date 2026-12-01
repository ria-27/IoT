##PUSH BUTTON is a sensor
#program to control LED using push button and toggle switch
from gpio import*
from time import*
pinMode(0,OUTPUT)
pinMode(1,OUTPUT)
pinMode(2,IN) 
pinMode(3,IN)
i=0
while True:        
	digitalWrite(0,HIGH)
	delay(1000)
	digitalWrite(0,LOW)   
	delay(1000) 
	digitalWrite(1,HIGH)
	delay(1000)
	digitalWrite(1,LOW)   
	delay(1000)
	digitalWrite(2,HIGH)
	delay(1000)
	digitalWrite(2,LOW)   
	delay(1000)
	digitalWrite(3,HIGH)
	delay(1000)
	digitalWrite(3,LOW)   
	delay(1000)
	
