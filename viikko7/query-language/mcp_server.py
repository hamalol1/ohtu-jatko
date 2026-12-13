from pathlib import Path
from mcp.server import MCPServer
from statistics import Statistics
from player_reader import PlayerReader
from query_parser import parse

URL = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players"
stats = Statistics(PlayerReader(URL))

LOG_FILE = Path(__file__).parent.parent / "mcp.log"

mcp = MCPServer("NHL-tilastot")


def log(message: str):
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        print(message, file=f)


@mcp.tool()
def top_scorers(how_many: int) -> list[str]:
    """Return the players with the most points in the NHL 2024-25 season."""
    log(f"top_scorers(how_many={how_many!r})")
    return [str(player) for player in stats.top_scorers(how_many)]


@mcp.tool()
def team_players(team: str) -> list[str]:
    """Return all players in the given NHL team (use 3-letter team code, e.g. 'NYR', 'EDM', 'PHI')."""
    log(f"team_players(team={team!r})")
    return [str(player) for player in stats.team(team.upper())]


@mcp.tool()
def query_players(query: str) -> list[str]:
    """Filter NHL 2024-25 players using the custom query language.

    Supported conditions:
    - team = XXX (3-letter team abbreviation, e.g. team = NYR)
    - <attribute> >= <number> (attributes: goals, assists, points)
    - <attribute> < <number> (attributes: goals, assists, points)

    Combine conditions with 'and' and 'or' ('and' binds tighter than 'or').
    Example: "team = NYR and goals >= 10 and goals < 20"
    """
    log(f"query_players(query={query!r})")
    matcher = parse(query)
    return [str(player) for player in stats.matches(matcher)]


if __name__ == "__main__":
    mcp.run()
