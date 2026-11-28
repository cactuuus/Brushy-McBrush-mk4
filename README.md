# Setup

1. Install Python 3.11 or later from [python.org](https://www.python.org/downloads/).

2. Add your user to the `dialout` or `uucp` group to access the serial port (Linux):

```bash
# On Ubuntu/Debian:
sudo usermod -a -G dialout $USER
# On Arch:
sudo usermod -a -G uucp $USER
```

3. Setup virtual environment:

```bash
python -m venv venv
# On Bash:
source venv/bin/activate
# On Fish:
source venv/bin/activate.fish
```

4. Install required packages:

```bash
pip install -r requirements.txt
```

5. Flash MicroPython firmware to the board. Use the given one in the folder `firmware/`, or download the latest one from [micropython.org](https://micropython.org/download/). Use `esptool` to flash the firmware:

```bash
# In both commands, you can specify the port like so if needed:
# --port /dev/ttyUSB0

# Erase content
esptool erase-flash
# Flash the firmware (replace firmware.bin with the actual firmware file)
esptool --baud 460800 write-flash 0x1000 firmware.bin
```

## Commands

```bash
mpremote run src/main.py    # run a local file on the board without saving it (fastest iteration)
mpremote cp src/main.py :   # copy a file to the board (":" = board root)
mpremote cp -r src/ :       # copy a directory to the board
mpremote cp :main.py src/   # copy a file from the board to local
mpremote ls                 # list files on the board
mpremote repl               # interactive shell (Ctrl+] to exit)
mpremote reset              # soft reset, restarts main.py
mpremote rm :main.py        # delete a file on the board
```
