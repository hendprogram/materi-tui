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
# JUDUL PROGRAM
# =========================
judul = figlet_format("HUKUM OHM")
print(Fore.CYAN + judul)

# =========================
# INFO PROGRAM
# =========================
console.print(
    Panel(
        "Menghitung tegangan listrik\n"
        "Rumus: V = I × R",
        title="INFO PROGRAM",
        style="bold blue"
    )
)

logger.info("Program Hukum Ohm dimulai")

# =========================
# INPUT USER
# =========================
try:
    arus = float(input(Fore.YELLOW + "Masukkan arus (I) dalam ampere: "))
    hambatan = float(input(Fore.YELLOW + "Masukkan hambatan (R) dalam ohm: "))
    logger.success(f"Input diterima: I={arus}, R={hambatan}")
except ValueError:
    logger.error("Input bukan angka")
    print(Fore.RED + "Input harus berupa angka!")
    exit()

# =========================
# PROSES
# =========================
print(Fore.BLUE + "\nMenghitung tegangan...")
for _ in tqdm(range(5)):
    time.sleep(0.4)

tegangan = arus * hambatan
logger.success("Perhitungan selesai")

# =========================
# OUTPUT
# =========================
table = Table(title="HASIL PERHITUNGAN")

table.add_column("Parameter", style="cyan", justify="center")
table.add_column("Nilai", style="green", justify="center")

table.add_row("Arus (I)", f"{arus} A")
table.add_row("Hambatan (R)", f"{hambatan} Ω")
table.add_row("Tegangan (V)", f"{tegangan} Volt")

console.print(table)

# =========================
# PENUTUP
# =========================
print(Fore.GREEN + Style.BRIGHT + "Perhitungan berhasil ✔")
logger.info("Program selesai")
