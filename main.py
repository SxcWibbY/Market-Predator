import json
import platform


def check_system():
    """Return the status and version of the running Python interpreter."""
    return {"status": "ok", "python_version": platform.python_version()}


if __name__ == "__main__":
    print(json.dumps(check_system()))
