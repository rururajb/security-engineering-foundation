from pathlib import Path
import re

FAILED_PATTERN = re.compile(
            r"^(?P<month>\w{3})\s+"
            r"(?P<day>\d{1,2})\s+"
            r"(?P<time>\d{2}:\d{2}:\d{2}).*?"
            r"Failed password for "
            r"(?:invalid user )?"
            r"(?P<user>\S+) from "
            r"(?P<ip>\S+)"
)

def read_log(path):
    log_path = Path(path)

    with log_path.open("r") as file:
        for line in file:
            match = FAILED_PATTERN.search(line)

            if match:
                print(match.group("user"))
                print(match.group("ip"))

def main():
    read_log("data/auth/sample_auth.log")


if __name__ == "__main__":
    main()

