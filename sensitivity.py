"""Sensitivity conversion based on yaw (degrees per mouse count)."""

# Yaw values commonly used for these games.
GAMES = {
    "cs2": 0.022,
    "valorant": 0.07,
    "apex": 0.022,
    "overwatch2": 0.0066,
}


def convert_sensitivity(sens: float, dpi: int, from_game: str, to_game: str) -> dict:
    if sens <= 0 or dpi <= 0:
        raise ValueError("sens and dpi must be positive")
    from_yaw = GAMES[from_game]
    to_yaw = GAMES[to_game]
    counts_per_360 = 360.0 / (from_yaw * sens)
    cm360 = counts_per_360 / dpi * 2.54
    to_sens = 360.0 / (to_yaw * counts_per_360)
    return {"sens": to_sens, "cm360": cm360}
