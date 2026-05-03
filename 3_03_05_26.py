import sys
from pathlib import Path
from colorama import init, Fore, Style

def print_directory_tree(directory: Path, prefix: str = ""):

    try:
        
        entries = sorted(
            directory.iterdir(), 
            key=lambda x: (x.is_file(), x.name.lower())
        )
        entries_count = len(entries)

        for index, entry in enumerate(entries):
        
            is_last = index == entries_count - 1
            connector = " ┗ " if is_last else " ┣ "

            if entry.is_dir():
           
                print(f"{prefix}{connector}📂 {Fore.BLUE}{Style.BRIGHT}{entry.name}{Style.RESET_ALL}")
                
                extension = "   " if is_last else " ┃ "
                
                print_directory_tree(entry, prefix + extension)
            else:

                print(f"{prefix}{connector}📜 {Fore.GREEN}{entry.name}{Style.RESET_ALL}")
                
    except PermissionError:

        print(f"{prefix} ┗ 🚫 {Fore.RED}Доступ заборонено: {directory.name}{Style.RESET_ALL}")

def main():

    init(autoreset=True)

    if len(sys.argv) < 2:
        print(f"{Fore.RED}Помилка: Не вказано шлях до директорії.{Style.RESET_ALL}")
        print(f"Використання: python {sys.argv[0]} /шлях/до/директорії")
        sys.exit(1)

    target_path = Path(sys.argv[1])

    if not target_path.exists():
        print(f"{Fore.RED}Помилка: Вказаний шлях '{target_path}' не існує.{Style.RESET_ALL}")
        sys.exit(1)

    if not target_path.is_dir():
        print(f"{Fore.RED}Помилка: Вказаний шлях '{target_path}' веде до файлу, а не до директорії.{Style.RESET_ALL}")
        sys.exit(1)

    print(f"📦 {Fore.CYAN}{Style.BRIGHT}{target_path.absolute().name}{Style.RESET_ALL}")
    
    print_directory_tree(target_path)

if __name__ == "__main__":
    main()
    