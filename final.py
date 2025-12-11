from gpiozero import DistanceSensor, LED, Button
from time import sleep

sensor = DistanceSensor(17, 18 max_distance=1, threshold_distance=0.2)
led = LED(16)
button = Button(1)


While True:
	if sensor.when_in_range >5 = led.on

	else: led.off

button.is_pressed(quit)
