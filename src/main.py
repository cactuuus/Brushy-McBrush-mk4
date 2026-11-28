import time, sys, machine
import config
from motor import Motor
from library import Library

motor = Motor(config.MOTOR_PIN_NO, freq=config.MOTOR_FREQ)

try:
    library = Library(config.SONGS_DIR, config.SONGS_EXT)
    while True:
        library.next_song()
        library.play(motor)
    
except Exception as e:
    sys.print_exception(e)
    try:
        motor.set(0)
    finally:
        motor.destroy()
    time.sleep(10)
    machine.reset()