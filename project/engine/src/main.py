"""Host de Native Messaging de See It Grab: arranca y atiende los mensajes del navegador."""

import logging
import os
import sys
from logging.handlers import RotatingFileHandler
from pathlib import Path

from messaging import handle, read_message, write_message

LOG_FILE = Path(__file__).resolve().parent.parent / "host.log"


def main() -> None:
    # stdout es el canal con el navegador: lo apartamos y todo lo demás
    # (prints de librerías, salida de ffmpeg) va a stderr.
    channel = os.fdopen(os.dup(1), "wb")
    os.dup2(2, 1)
    sys.stdout = sys.stderr
    logging.basicConfig(
        level=logging.DEBUG,
        format="%(asctime)s  %(message)s",
        datefmt="%H:%M:%S",
        handlers=[
            RotatingFileHandler(LOG_FILE, maxBytes=1_000_000, backupCount=1, encoding="utf-8"),
            logging.StreamHandler(sys.stderr),
        ],
    )

    def send(message: dict) -> None:
        write_message(channel, message)

    while (message := read_message(sys.stdin.buffer)) is not None:
        handle(message, send)


if __name__ == "__main__":
    main()
