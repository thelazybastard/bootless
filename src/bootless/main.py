import sys

def main() -> None:
    args = sys.argv

    print(args)

    if not validate_args(args):
        print("Usage: uv run bootless start")





def validate_args(argument: list[str]):
    return len(argument) == 2 and argument[1].strip().lower() == "start"

if __name__ == "__main__":
    main()