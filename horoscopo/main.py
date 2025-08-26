from utils import titulo, subtitulo, input_data, Cores
from signos import descobrir_signo

def main():
    titulo("HORÓSCOPO DO DIA")

    data = input_data()
    dia, mes = data.day, data.month

    signo, mensagem = descobrir_signo(dia, mes)

    subtitulo(f"Seu signo é: {Cores.OKGREEN}{signo}{Cores.ENDC}")
    print(f"\n{Cores.OKBLUE}Mensagem do dia:{Cores.ENDC} {mensagem}")

    print(f"\n{Cores.BOLD}{Cores.WARNING}✨ Boa sorte e aproveite seu dia! ✨{Cores.ENDC}\n")

if __name__ == "__main__":
    main()
