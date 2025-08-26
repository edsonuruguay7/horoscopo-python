from datetime import datetime

# Cores para deixar bonito no terminal
class Cores:
    HEADER = "\033[95m"
    OKBLUE = "\033[94m"
    OKCYAN = "\033[96m"
    OKGREEN = "\033[92m"
    WARNING = "\033[93m"
    FAIL = "\033[91m"
    ENDC = "\033[0m"
    BOLD = "\033[1m"

def titulo(texto: str):
    print(f"{Cores.HEADER}{Cores.BOLD}\n{'='*40}\n{texto.center(40)}\n{'='*40}{Cores.ENDC}")

def subtitulo(texto: str):
    print(f"\n{Cores.OKCYAN}{'-'*30}\n{texto}\n{'-'*30}{Cores.ENDC}")

def input_data():
    while True:
        try:
            data = input("Digite sua data de nascimento (DD/MM/AAAA): ")
            return datetime.strptime(data, "%d/%m/%Y")
        except ValueError:
            print(f"{Cores.FAIL}Formato inválido! Use DD/MM/AAAA.{Cores.ENDC}")
