import sys 
from core.executor import execute_action
from core.utils import print_banner

def main():
    print_banner()
    args = sys.argv[1:]
    if not args or args[0] != "install":
        print("Gunakan: ina install <nama-paket>")
        return
    execute_action(args[1])

if __name__ == "__main__":
    main()