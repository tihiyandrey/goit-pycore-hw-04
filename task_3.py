import sys
from pathlib import Path
from colorama import init, Fore, Style

init(autoreset=True)

def print_tree(dir_path: Path, prefix: str = "") -> None:
  try:
    entries = list(dir_path.iterdir())
  except PermissionError:
    print(prefix + "└── " + Fore.RED + "[доступ заборонено]" + Style.RESET_ALL)
    return
  except OSError as e:
    print(prefix + "└── " + Fore.RED + f"[помилка читання: {e}]" + Style.RESET_ALL)
    return

  entries.sort(key=lambda p: (p.is_file(), p.name.lower()))

  for i, entry in enumerate(entries):
    is_last = i == len(entries) - 1
    branch = "└── " if is_last else "├── "

    if entry.is_dir():
      print(prefix + branch + Fore.BLUE + Style.BRIGHT + entry.name + "/" + Style.RESET_ALL)
      extension = "    " if is_last else "│   "
      print_tree(entry, prefix + extension)
    else:
      print(prefix + branch + Fore.GREEN + entry.name + Style.RESET_ALL)

def main() -> int:
  if len(sys.argv) != 2:
    print("Використання: python tree.py <шлях_до_директорії>", file=sys.stderr)
    return 2

  path_str = sys.argv[1]
  path = Path(path_str)

  if not path.exists():
    print(f"Помилка: шлях не існує — {path}", file=sys.stderr)
    return 1

  if not path.is_dir():
    print(f"Помилка: шлях не є директорією — {path}", file=sys.stderr)
    return 1

  print(Fore.BLUE + Style.BRIGHT + path.resolve().name + "/" + Style.RESET_ALL)
  print_tree(path.resolve())
  return 0

if __name__ == "__main__":
    raise SystemExit(main())
