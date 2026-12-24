One .rom file per game goes in this folder: ikari.rom, ikarijp.rom,
victroad.rom and dogosoke.rom. Build them from your own MAME sets with

    python3 tools/make_rom.py <folder with the zips> -o <SD card root>

(the script is in https://github.com/RndMnkIII/IkariWarriors_Pocket and follows
the .mra files of the MiSTer core; the "mra" tool gives the same result). No ROMs are distributed.

The Analogizer settings are read from Assets/analogizer/common/analogizer.bin.
