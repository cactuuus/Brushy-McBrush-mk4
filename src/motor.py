from machine import Pin, PWM

class Motor:
    """
    A class to control a motor using PWM on a specified pin.
    """
    def __init__(self, pin_no, freq=1000):
        self.pwm = PWM(Pin(pin_no, Pin.OUT), freq=freq, duty_u16=0)

    def set(self, percentage: int):
        """
        Set the motor speed as a percentage (0-100).
        """
        if not 0 <= percentage <= 100:
            raise ValueError("Percentage must be between 0 and 100")
        duty = int(65535 / 100 * percentage)
        self.pwm.duty_u16(duty)

    def destroy(self):
        """
        Deinitialize the PWM to free up the pin.
        """
        self.pwm.deinit()

