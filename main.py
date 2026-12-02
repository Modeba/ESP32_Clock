from machine import Pin, SoftI2C, lightsleep
from ssd1306 import SSD1306_I2C
from clock_digits import draw_hour
from math import sin, cos, pi
import time

from georgian_font_noto import GLYPHS
from sprites import draw_sprite, SUN, MOON

i2c = SoftI2C(sda=Pin(23), scl=Pin(22))
display = SSD1306_I2C(128, 64, i2c)

mid_x = display.width // 2
mid_y = display.height // 2
radius = 30

weekdays = ['ორშ', 'სამ', 'ოთხ', 'ხუთ', 'პარ', 'შაბ', 'კვი']
months   = ['იან', 'თებ', 'მარ', 'აპრ', 'მაი', 'ივნ', 'ივლ', 'აგვ', 'სექ', 'ოქტ', 'ნოე', 'დეკ']

def draw_dot(display, x, y, location, size, radius, color):
    angle = 2 * pi * location / 60

    dot_x = x + round(radius * sin(angle))
    dot_y = y - round(radius * cos(angle))
    
    display.ellipse(dot_x, dot_y, size, size, color, True)

def draw_letter(display, letter, x, y):
    bitmap = GLYPHS[letter]

    for row, row_bits in enumerate(bitmap):
        for column in range(8):
            mask = 0b10000000 >> column
            if row_bits & mask:
                display.pixel(x + column, y + row, 1)

while True:
    display.fill(0)
    
    month, date, hour, minute, second, weekday = time.gmtime()[1:7]
    if 8 <= hour < 20: draw_sprite(display, SUN, 112, 0)
    else: draw_sprite(display, MOON, 112, 16)
    hour = hour % 12 or 12
    
    draw_dot(display, mid_x, mid_y, second, 2, 28, 1) # Seconds
    draw_dot(display, mid_x, mid_y, second, 1, 28, 0) # Seconds
    draw_dot(display, mid_x, mid_y, minute, 4, 27, 1) # Minutes
    draw_dot(display, mid_x, mid_y, minute, 2, 27, 0) # Minutes
    draw_hour(display, hour, mid_x, mid_y)		      # Hours
    
    display.rect(0, 0, 22, 13, 1)
    display.text("{:02d}".format(date), 3, 3)
    for i in  range(3):
        draw_letter(display, months[month -1][i], i * 8, 14)
    for i in range(3):
        draw_letter(display, weekdays[weekday][i], i * 8, 29)
    
    display.show()
    time.sleep(1)