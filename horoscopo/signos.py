signos = [
    ("Áries", (3, 21), (4, 19), "Coragem e iniciativa. Hoje é dia de começar algo novo!"),
    ("Touro", (4, 20), (5, 20), "Paciência e persistência. Foque no que te dá estabilidade."),
    ("Gêmeos", (5, 21), (6, 20), "Comunicação em alta. Converse e troque ideias."),
    ("Câncer", (6, 21), (7, 22), "Sensibilidade aflorada. Cuide da sua intuição."),
    ("Leão", (7, 23), (8, 22), "Brilhe sem medo! Sua energia contagia todos ao redor."),
    ("Virgem", (8, 23), (9, 22), "Organização é sua força. Aproveite para planejar."),
    ("Libra", (9, 23), (10, 22), "Equilíbrio é a chave. Resolva conflitos com calma."),
    ("Escorpião", (10, 23), (11, 21), "Transformação. Deixe para trás o que não serve mais."),
    ("Sagitário", (11, 22), (12, 21), "Expansão e aventura. Um bom dia para aprender algo novo."),
    ("Capricórnio", (12, 22), (1, 19), "Responsabilidade e foco. Avance com disciplina."),
    ("Aquário", (1, 20), (2, 18), "Inovação no ar. Pense diferente, que dará certo."),
    ("Peixes", (2, 19), (3, 20), "Sensibilidade e empatia. Conecte-se com as pessoas."),
]

def descobrir_signo(dia: int, mes: int):
    for signo, (m_ini, d_ini), (m_fim, d_fim), mensagem in signos:
        if (mes == m_ini and dia >= d_ini) or (mes == m_fim and dia <= d_fim):
            return signo, mensagem
    return None, "Não encontrado"
