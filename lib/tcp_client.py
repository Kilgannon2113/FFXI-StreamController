import socket

DEFAULT_HOST = "127.0.0.1"
DEFAULT_PORT = 19769


def send_command(
    command: str,
    host: str = DEFAULT_HOST,
    port: int = DEFAULT_PORT,
    timeout: float = 2.0,
) -> bool:
    """
    Sends a single TCP command to the target server.

    Returns:
        True if the command was sent successfully.
        False if any socket error occurred.
    """
    if not command:
        return False

    try:
        with socket.create_connection((host, port), timeout=timeout) as sock:
            sock.sendall((command + "\n").encode("utf-8"))
        return True

    except (socket.timeout, socket.error) as err:
        print(f"[FFXIPlugin] TCP send failed: {err}")
        return False
