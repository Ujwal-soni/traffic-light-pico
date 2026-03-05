import machine
import utime
import _thread
ledred=machine.Pin(13,machine.Pin.OUT)
ledblue=machine.Pin(14,machine.Pin.OUT)
ledgreen=machine.Pin(15,machine.Pin.OUT)
button = machine.Pin(16,machine.Pin.IN, machine.Pin.PULL_DOWN)
buzzer=machine.Pin(12,machine.Pin.OUT)
global button_pressed
button_pressed=False

def button_reader_thread():
    global button_pressed
    while True:
        if button.value()==1:
            button_pressed=True
        utime.sleep(0.01)
_thread.start_new_thread(button_reader_thread, ())
while True:
    if button_pressed==True:
        ledred.value(1)
        for i in range(10):
            buzzer.value(1)
            utime.sleep(0.2)
            buzzer.value(0)
            utime.sleep(0.2)
        global button_pressed
        button_pressed=False
    ledred.value(1)
    utime.sleep(3)
    ledred.value(0)
    ledblue.value(1)
    utime.sleep(1)
    ledblue.value(0)
    ledgreen.value(1)
    utime.sleep(3)
    ledgreen.value(0)
    ledblue.value(1)
    utime.sleep(1)
    ledblue.value(0)