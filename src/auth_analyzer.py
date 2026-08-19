from pathlib import Path


def read_log(path):
    log_path = Path(path)

    with log_path.open("r") as file:
        for line in file:
            if "Failed password" in line:
                print(line.strip())


def main():
    read_log("data/auth/sample_auth.log")


if __name__ == "__main__":
    main()