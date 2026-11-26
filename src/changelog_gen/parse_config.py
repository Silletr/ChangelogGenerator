#    ┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
#    ┃              import architecture:               ┃
#    ┃     pathlib.Path -> to find & write config      ┃
#    ┃         tomllib -> to read .toml config         ┃
#    ┃    tomli_w -> to write new lines  in config     ┃
#    ┃          loguru.logger -> for logging           ┃
#    ┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛

from pathlib import Path
from tomllib import load
from tomli_w import dumps
from loguru import logger

config_path: Path = Path.home().joinpath(
    ".config",
    "changelog_generator",
    "config.toml"
)
