# SNK Ikari Warriors / Victory Road for Analogue Pocket (with Analogizer support)

![Ikari Warriors / Victory Road](docs/ikariwarriors_banner.png)

openFPGA core **RndMnkIII.IkariWarriors** for the Analogue Pocket, version 1.2.0, with support for the Analogizer adapter by @RndMnkIII: analog video to CRT TVs and monitors, and SNAC controllers.

> **This core is a port of the original MiSTer core by @RndMnkIII, [Arcade-IkariWarriors_MiSTer](https://github.com/RndMnkIII/Arcade-IkariWarriors_MiSTer).** The recreation of the arcade hardware is the same code, taken directly from that repository. This repository holds only what is specific to the Analogue Pocket.

Follow core updates and news on Twitter: [@RndMnkIII](https://twitter.com/RndMnkIII). This project is a hobby, but it requires investing in arcade game boards and specific tools, so any donation is welcome: [ko-fi.com/rndmnkiii](https://ko-fi.com/rndmnkiii).

## The games
Ikari Warriors and Victory Road are run and gun vertical shooters developed by SNK in 1986. Victory Road is the sequel to Ikari Warriors. They came out when many Commando clones were on the market. What set Ikari Warriors apart were its rotary joysticks and two players playing at the same time.

Ikari Warriors follows Ralf Jones and Clark Steel (Paul and Vince outside Japan) battling through hordes of enemies. According to designer Keiko Iju, the game was inspired by the Rambo films of the time. Its name comes from the Japanese title of Rambo: First Blood Part II (Rambo: Ikari no Dasshutsu, "The Angry Escape").

Supported sets: Ikari Warriors, Ikari (Japan), Victory Road and Dogou Souken. Victory Road and Dogou Souken include the Yamaha Y8950 (MSX-AUDIO) with its ADPCM unit, for their digitized voices and sound effects.

## Installation
1. Download `IkariWarriors-Pocket-<version>.zip` from [Releases](https://github.com/RndMnkIII/IkariWarriors_Pocket/releases). Development builds are the `IkariWarriors-Pocket` artifact of each run in the Actions tab.
2. Unzip it onto the root of the SD card.
3. Build the ROM files from your own MAME sets (Python 3). No ROMs are distributed.

```
git clone --recursive https://github.com/RndMnkIII/IkariWarriors_Pocket
python3 IkariWarriors_Pocket/tools/make_rom.py <folder with the MAME zips> -o <SD card root>
```

This writes `ikari.rom`, `ikarijp.rom`, `victroad.rom` and `dogosoke.rom` (the ones whose zips are found) to `Assets/ikariwarriors/common/`. The ROM layout is read from the `.mra` files of the MiSTer core, so both cores always use the same sets. When the core starts, pick the game.

4. Configure the Analogizer with **[Analogizer Toolbox](https://github.com/RndMnkIII/AnalogizerToolbox)**, the recommended method: it writes `Assets/analogizer/common/analogizer.bin`, which this core reads at start-up. See [Analogizer.md](Analogizer.md).

**Remove any game cartridge from the Pocket:** the core drives the cartridge port for the Analogizer.

## Controls
| Action | Pocket / Dock pad | Keyboard P1 | Keyboard P2 |
|---|---|---|---|
| Move | D-pad | Arrows | R, F, D, G (up, down, left, right) |
| Shot | A | Left Ctrl | A |
| Grenade | B | Left Alt | S |
| Rotate left / right | L / R | Z / X | Q / W |
| Start | Start | 1 | 2 |
| Coin | Select | 5 | 6 |

The original rotary joystick is emulated with L and R. The keyboard is a PS/2 keyboard on the Analogizer SNAC port. When it is used together with a NES or SNES pad on the pass-through of the PS/2 SNAC adapter, that single pad is player 1: the pad and the P1 keys control player 1 at the same time, and the P2 keys control player 2.

## Core menu
* **Reset Game**.
* **Rotary speed**: speed of the emulated rotary joystick (Normal, Slow, Fast, Very fast).
* **Game speed**: NTSC 59.94 Hz (default) or native 61.47 Hz. Changing it restarts the game. The native rate is slightly above the range documented by Analogue (about 47 to 61 Hz), and its analog output is not strictly NTSC.
* **Analog rotate**: Off, 90 CW or 90 CCW. Affects the Analogizer output only.
* **Rotated YPbPr**: 480i or 480p.
* **Rotated filter**: Sharp (one source row per line) or Smooth (blends the two rows a line covers: less flicker in 480i, more even scaling, slightly softer).
* **SNAC pads**: player assignment of the SNAC controllers, or as set in `analogizer.bin`.
* **DIP** switches of the arcade board: no kill, fire buttons, lives, coins A and B, difficulty, game mode, bonus life and continue.

The Pocket screen and the Dock show the game with the openFPGA scaler.

## Analogizer
The core is configured with **[Analogizer Toolbox](https://github.com/RndMnkIII/AnalogizerToolbox)**. Video modes, screen rotation and SNAC controllers are explained in detail in **[Analogizer.md](Analogizer.md)**. In short:

* Without rotation (native picture): RGBS, RGsB, YPbPr, Y/C (NTSC and PAL) at 15 kHz, and the SVGA scandoubler (31 kHz, scanlines or HQ2x).
* With rotation (picture upright on a horizontal screen): RGBS, RGsB and Y/C (NTSC and PAL) 480i, YPbPr 480i or 480p, and SVGA 640x480.
* Controllers (two players at most): PSX, N64, NES/SNES, DB15 and PS/2 keyboard.

![Video modes and screen rotation](docs/pocket_video_modes.png)

## Repository layout
| Path | Contents |
|---|---|
| `common/` | Git submodule: [Arcade-IkariWarriors_MiSTer](https://github.com/RndMnkIII/Arcade-IkariWarriors_MiSTer). Its `rtl/` is the arcade hardware, shared with the MiSTer core. Its `releases/*.mra` describe the ROM sets. |
| `src/fpga/` | Quartus project (`ap_core`): APF, `core/` (Pocket top level, memories, rotation, keyboard, game speed) and `analogizer/`. |
| `dist/` | SD card files: core and platform definitions, platform image. |
| `tools/` | ROM builder, packaging and CI helpers. |
| `sim/` | Verilator tests of the Pocket modules. |

The arcade RTL is not copied here. A change in the common code is made once in the MiSTer repository, and this repository then moves the `common` submodule to that commit:

```
git submodule update --remote common
git commit -am "Update common RTL"
```

## Building
Everything is built by GitHub Actions (`.github/workflows/build.yml`) on every push to `main` and on pull requests:
1. Verilator tests: external memories, rotation frame buffer and video timing, PS/2 keyboard and game speed.
2. Quartus 21.1 compile, with reports of resources, PLL and timing (failing paths if timing is not met).
3. Packaging of the SD card ZIP (`IkariWarriors-Pocket`). The bitstream is bit-reversed to `bitstream.rbf_r`.

To build locally, clone with `--recursive` and compile `src/fpga/ap_core.qpf` with Quartus Prime Lite 21.1.

## Authorship
The recreation of the Ikari Warriors arcade hardware (the `rtl/` of the MiSTer core, included here through `common/`) is **100% the original development of @RndMnkIII** (Francisco Javier Fuentes Moreno), with two exceptions that are not covered by that statement:
* The Yamaha MSX-AUDIO chip (Y8950, with its ADPCM) used by Victory Road. Its FM part is JTOPL by Jose Tejada.
* The adaptation to the Analogue Pocket and Analogizer: this repository, and the hooks it needs in the common RTL (`IKARI_EXT_GFX`).

Both were developed by **Claude** (Anthropic's AI model), under the direction of @RndMnkIII. The Analogizer adapter and its original modules are the work of @RndMnkIII.

## Third party cores
* Analogue Pocket Framework (APF) by Analogue.
* `data_loader.sv`, `sound_i2s.sv` and `sync_fifo.sv` by Adam Gastineau (agg23).
* Analogizer modules: their authors are credited in the header of each file.
* Daniel Wallner T80 core ([opencores.org](https://opencores.org/projects/t80)).
* JTOPL, FPGA clone of Yamaha OPL hardware, by Jose Tejada, @topapate ([github.com/jotego/jtopl](https://github.com/jotego/jtopl)).
* Based on Tim Rudy's 7400 TTL library ([github.com/TimRudy/ice-chips-verilog](https://github.com/TimRudy/ice-chips-verilog)).
* `rom_loader.sv` by Kitrinx, and the PLL reconfiguration modules of `sys/pll_cfg`.

## License
GPL-3.0, see [LICENSE](LICENSE).
