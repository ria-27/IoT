#LED BLINK ONE AFTER THE OTHER - RING COUNTER (CLOCKWISE OR ANTI)
from gpio import*
from time import*
pinMode(0,OUTPUT)
i=0
while True:       
	digitalWrite(0,LOW)   
	delay(1000)           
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
