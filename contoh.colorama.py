from colorama import Fore, Style, init
init()

print(Fore.GREEN + "Data berhasil diproses")
print(Fore.YELLOW + "Sedang memproses data...")
print(Fore.RED + "Error: data tidak valid")
print(Style.RESET_ALL)
