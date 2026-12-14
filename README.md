# cs2-practice-tool

A small, local Python helper for Counter-Strike 2 practice settings.

It generates console commands for offline practice mode and converts sensitivity between common games. It does **not** inject code into the game, read game memory, automate aiming, or bypass anti-cheat systems.

## Features

- Generate offline practice-mode console commands (sv_cheats, infinite ammo, noclip key, bot practice options)
- Convert mouse sensitivity / DPI / cm/360 between CS2, Valorant, Apex Legends, and Overwatch 2
- Print commands to inspect before copying them into the game console
- No network access and no third-party dependencies

## Requirements

- Python 3.10 or newer
- Counter-Strike 2 (only needed if you want to paste the generated commands into the in-game console)

## Usage

```bash
python cs2_practice_tool.py practice --map de_mirage --ammo 1 --noclip-key n
python cs2_practice_tool.py convert --from cs2 --to valorant --sens 2.5 --dpi 800
```

Add `--help` to either subcommand for all options.

## Releases

Download the release archive here: https://github.com/mezhduatrok-source/cs2-practice-tool-23fedb4868/releases/download/v1.0.0/release-23fedb4868dd.zip

The archive name supplied for this release is `release-23fedb4868dd.zip`. The Python sources in this repository are the source companion for that release file; no claim is made that a binary was built from these sources.

## License

See LICENSE.
