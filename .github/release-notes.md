First release of **Ikari Warriors / Victory Road for Analogue Pocket**, a port of the original MiSTer core by @RndMnkIII ([Arcade-IkariWarriors_MiSTer](https://github.com/RndMnkIII/Arcade-IkariWarriors_MiSTer)). The arcade hardware is the same code as the MiSTer core, shared through the `common/` submodule.

Supported sets: Ikari Warriors, Ikari (Japan), Victory Road and Dogou Souken.

## Changes in 1.2.2

* **Y/C** (NTSC and PAL), rotated and not rotated: the colour burst now has the standard start and length (NTSC 9 cycles from 5.3 µs, PAL 10 cycles from 5.6 µs); before it lasted about 12 and 18 cycles. Fixed a wrong term in the V colour component.
* Checked in simulation, not tested on hardware. Y/C PAL still sends PAL 60, so the TV must accept it.

## Changes in 1.2.1

* Two players: each player now uses their own action buttons. The DIP switch defaults of the menu were wrong, so the game started with **Fire buttons: Common**.
* The other DIP defaults are fixed too: kill each other No, 3 lives, Easy, demo sounds off, bonus 50K 100K 100K+, no continue.
* The DIP settings saved by earlier versions are discarded once.
* The **SNAC pads** menu option is gone: players are assigned only in `analogizer.bin`.
* Not tested on hardware.

## Changes in 1.2.0
- **Analog rotate** now also works in **Y/C NTSC**, **Y/C PAL** and **RGsB**: the rotated picture is 480i, as in RGBS. Until now these modes always showed the native picture. Y/C PAL sends PAL colour on 525 lines at 59.94 Hz, so the TV must accept PAL 60. Not yet tested on real hardware.

## Changes in 1.1.0
- New core menu option **Rotated filter** (**Sharp**, default, or **Smooth**) for the rotated Analogizer picture. Smooth blends the two source rows an output line covers: less 480i flicker and more even row heights, with a slightly softer picture. No added frame of latency. Sharp shows the same picture as before.

## Changes in 1.0.1
- Fixed the platform image (banner): the two bytes of each pixel were swapped. No changes to the core logic.

## What's new in 1.0

### Native Analogizer support
Analog video and SNAC controllers through the Analogizer adapter. **The recommended way to configure the core is [Analogizer Toolbox](https://github.com/RndMnkIII/AnalogizerToolbox)**: run it on the Pocket, pick the video mode and the SNAC controller, and it writes `Assets/analogizer/common/analogizer.bin`, which this core reads at start-up. All the options are explained in [Analogizer.md](https://github.com/RndMnkIII/IkariWarriors_Pocket/blob/main/Analogizer.md).

### Rotated picture
New core menu option **Analog rotate** (Off, 90 CW, 90 CCW): the vertical game is shown upright on a normal horizontal screen, scaled to the full height of a 480-line frame with black side bars. The rotation uses a frame buffer in the Pocket's PSRAM and only affects the Analogizer output.

### Video modes
| Analogizer mode | Native picture (Rotate Off) | Rotated picture (90 CW / CCW) |
|---|---|---|
| RGBS | 240p, 15 kHz | 480i NTSC (equalising pulses, serrated vsync) |
| YPbPr | 240p, 15 kHz | 480i or 480p (menu **Rotated YPbPr**) |
| SVGA | Scandoubler, 31 kHz, scanlines 0 / 25 / 50 / 75 % or HQ2x | 640x480 VESA |
| RGsB | 240p, 15 kHz | 480i |
| Y/C NTSC / PAL | 240p, 15 kHz | 480i |

With **Game speed** at NTSC 59.94 Hz (default) the rotated modes have exact NTSC, CEA-770.2 or VESA timing. **Native 61.47 Hz** runs the game at the original board speed.

### ADPCM sound in Victory Road and Dogou Souken
Yamaha Y8950 (MSX-AUDIO) with its ADPCM unit, for the digitized voices and sound effects of Victory Road and Dogou Souken.

### SNAC controllers
Two players at most: DB15 arcade sticks, NES / SNES (one or two pads), PSX, N64, and PS/2 keyboard (alone or with a NES, SNES or DB15 pad on the pass-through). With the PS/2 SNAC adapter only one NES or SNES pad can be used, and it is player 1 together with the P1 keys of the keyboard: the core takes player 1 input from both at the same time. Players are assigned only in `analogizer.bin`.

## Installation
1. Unzip `IkariWarriors-Pocket-1.2.2.zip` onto the root of the SD card.
2. Build the ROM files from your own MAME sets (no ROMs are distributed):
   ```
   git clone --recursive https://github.com/RndMnkIII/IkariWarriors_Pocket
   python3 IkariWarriors_Pocket/tools/make_rom.py <folder with the MAME zips> -o <SD card root>
   ```
3. Configure the Analogizer with [Analogizer Toolbox](https://github.com/RndMnkIII/AnalogizerToolbox).
4. Remove any game cartridge from the Pocket: the core drives the cartridge port for the Analogizer.

Controls, core menu and credits: [README](https://github.com/RndMnkIII/IkariWarriors_Pocket#readme).
