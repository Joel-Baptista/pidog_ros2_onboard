

Tested setup:
- RaspberryPi Zero 2W
- Ubuntu 22.04
- ROS2 Kilted Base (No GUI tools)


Dependencies:
- git clone -b v2.0 https://github.com/sunfounder/robot-hat.git (Include in PYTHONPATH)
- apt install python3-gpiozero python3-smbus2 i2c-tools


Legacy python dependencies:
'smbus2',
'gpiozero',
'pyaudio',
'spidev',
'pyserial',
'pillow',
"'pygame>=2.1.2'",

Legacy apt dependencies:
'raspi-config',
"i2c-tools",
"espeak",
'libsdl2-dev',
'libsdl2-mixer-dev',
'portaudio19-dev',  # pyaudio
'sox',

When installing robot-hat dependencies, hardcode debian version to 12 in install.py file.