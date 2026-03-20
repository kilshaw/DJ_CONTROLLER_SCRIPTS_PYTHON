
Collection of DJ MIDI Controller Mappers
Simon Kilshaw 2026
1)UNIX STANDALONE APPS
2)A collection of Python-based MIDI utilities that map VTT and Silvercrest SDJ 100 A1 DJ controllers to custom MIDI CC outputs. Each script can be run as a standalone macOS app, converting controller inputs into relative or absolute MIDI messages for use with DJ software, virtual mixers, or other MIDI-enabled applications.

Supported Controllers
Controller	Inputs	Outputs	Notes
VTT USB VVT-1 / VVT101	Jogwheel CC 102, Channel 7; Crossfader CC 99, Channel 7	CC1 (relative), CC2 (absolute)	Jogwheel supports relative accumulation; crossfader is absolute
Silvercrest SDJ 100 A1	Platter 1 CC 24, Channel 0; Platter 2 CC 25, Channel 0	CC1 (Platter 1), CC3 (Platter 2)	Platter 1 can be reversed; relative accumulation applied to jogwheels
Controller Mapping Diagrams
VTT Controller
        [Jogwheel] (CC 102, ch7)
             ↑
             |  forward/backward
             ↓
        Relative CC1 (0-127)

        [Crossfader] (CC 99, ch7)
        ←----------------→
        Absolute CC2 (0-127)

Notes:

Jogwheel movements accumulate into CC1.

Crossfader sends absolute values directly to CC2.

Silvercrest SDJ 100 A1
      [Platter 1] (CC 24, ch0)     [Platter 2] (CC 25, ch0)
            ↑                               ↑
            | forward/backward              | forward/backward
            ↓                               ↓
      Relative CC1 (0-127)             Relative CC3 (0-127)

Optional: Platter 1 direction can be reversed

Notes:

Both platters use relative accumulation.

Platter 1 can be reversed for intuitive control.

Features

Converts jogwheel steps into accumulated MIDI CC values, clamped 0–127.

Crossfader support with absolute CC output.

Packaged as standalone macOS apps via PyInstaller.

Optional logging of incoming/outgoing MIDI messages.

Easy to customize CC numbers, channels, and jogwheel directions.

Installation
From Source
git clone https://github.com/kilshaw/DJ_CONTROLLER_SCRIPTS_PYTHON.git
cd dj-midi-mappers
python3 -m venv midi-env
source midi-env/bin/activate
pip install mido python-rtmidi

Run the desired script:

python vtt-master-performance.py
# or
python silvercrest-master-performance.py
Standalone macOS Apps
cd dist
./VTT\ MIDI.app      # for VTT controller
./Silvercrest\ MIDI.app  # for Silvercrest controller

The apps automatically detect MIDI input/output ports and map the controls.

Usage

Connect your controller via USB.

Launch the app or script.

Select the MIDI input/output ports.

Interact with your jogwheels, platters, and crossfader:

Controller	Input	Output
VTT	Jogwheel CC 102	CC1 (relative)
VTT	Crossfader CC 99	CC2 (absolute)
Silvercrest	Platter 1 CC 24	CC1 (relative, reversible)
Silvercrest	Platter 2 CC 25	CC3 (relative)

Configure your DJ software to receive the mapped CC messages.

Customization

Reverse jogwheel/platter direction by modifying delta calculations.

Change output CC numbers or channels by editing the outport.send calls.

Add additional button mappings by duplicating the message handling section.

Example: Reverse Silvercrest Platter 1:

if msg.value == JOG_FORWARD:
    delta = -1  # reversed
elif msg.value == JOG_BACKWARD:
    delta = 1
Dependencies

Python 3.10+

mido
 — MIDI library

python-rtmidi
 — RTMidi backend

PyInstaller
 — packaging scripts as standalone apps

License

MIT License — free and open-source.


Simon Kilshaw 2026
