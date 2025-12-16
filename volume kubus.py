# =========================
# IMPORT LIBRARY
# =========================
from pyfiglet import figlet_format
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from loguru import logger
from colorama import Fore, Style, init
from tqdm import tqdm
import time

init(autoreset=True)
console = Console()

# =========================
# JUDUL PROGRAM (PYFIGLET)
# =========================
judul = figlet_format("VOLUME KUBUS")
print(Fore.CYAN + judul)

# =========================
# INFO PROGRAM (RICH PANEL)
# =========================
console.print(
    Panel(
        "Program ini menghitung volume kubus\n"
        "Menggunakan terminal UI yang lebih rapi",
        title="INFO PROGRAM",
        style="bold blue"
    )
)

logger.info("Program dimulai")

# =========================
# INPUT USER
# =========================
try:
    sisi = float(input(Fore.YELLOW + "Masukkan panjang sisi kubus (cm): "))
    logger.success(f"Input diterima: sisi = {sisi}")
except ValueError:
    logger.error("Input bukan angka")
    print(Fore.RED + "Input harus berupa angka!")
    exit()

# =========================
# PROSES (TQDM)
# =========================
print(Fore.BLUE + "\nMenghitung volume...")
for _ in tqdm(range(5)):
    time.sleep(0.4)

volume = sisi ** 3
logger.success("Perhitungan selesai")

# =========================
# OUTPUT (RICH TABLE)
# =========================
table = Table(title="HASIL PERHITUNGAN")

table.add_column("Parameter", style="cyan", justify="center")
table.add_column("Nilai", style="green", justify="center")

table.add_row("Sisi Kubus", f"{sisi} cm")
table.add_row("Volume Kubus", f"{volume} cm³")

console.print(table)

# =========================
# PENUTUP
# =========================
print(Fore.GREEN + Style.BRIGHT + "Perhitungan berhasil ✔")
logger.info("Program selesai")
