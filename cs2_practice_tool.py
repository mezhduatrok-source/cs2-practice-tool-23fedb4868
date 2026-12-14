#!/usr/bin/env python3
"""Generate CS2 offline practice commands and convert mouse sensitivity."""
import argparse
import sys

from sensitivity import GAMES, convert_sensitivity


def build_practice_commands(map_name: str, infinite_ammo: bool, noclip_key: str, bots: int) -> list[str]:
    commands = [
        f"map {map_name}",
        "sv_cheats 1",
        "sv_infinite_ammo " + ("1" if infinite_ammo else "0"),
        "ammo_grenade_limit_total 5",
        f"bind {noclip_key} noclip",
        "r_drawothermodels 2",
    ]
    if bots > 0:
        commands += [f"bot_add {bots}", "mp_autoteambalance 0", "mp_limitteams 0"]
    return commands


def cmd_practice(args: argparse.Namespace) -> int:
    if len(args.noclip_key) != 1:
        print("--noclip-key must be a single key", file=sys.stderr)
        return 2
    for line in build_practice_commands(args.map, args.ammo, args.noclip_key, args.bots):
        print(line)
    return 0


def cmd_convert(args: argparse.Namespace) -> int:
    result = convert_sensitivity(args.sens, args.dpi, args.from_game, args.to_game)
    print(f"{args.from_game} sens {args.sens} @ {args.dpi} DPI")
    print(f"cm/360: {result['cm360']:.3f}")
    print(f"{args.to_game} sens: {result['sens']:.4f} @ {args.dpi} DPI")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="CS2 practice and sensitivity helper")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("practice", help="print offline practice console commands")
    p.add_argument("--map", default="de_mirage")
    p.add_argument("--ammo", type=int, choices=[0, 1], default=1)
    p.add_argument("--noclip-key", default="n")
    p.add_argument("--bots", type=int, default=0)
    p.set_defaults(func=cmd_practice)

    c = sub.add_parser("convert", help="convert sensitivity between games")
    c.add_argument("--from", dest="from_game", choices=sorted(GAMES), default="cs2")
    c.add_argument("--to", dest="to_game", choices=sorted(GAMES), default="valorant")
    c.add_argument("--sens", type=float, required=True)
    c.add_argument("--dpi", type=int, default=800)
    c.set_defaults(func=cmd_convert)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
