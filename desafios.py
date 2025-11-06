"""
Desafio Módulo Git

Neste arquivo você encontrará funções **incompletas** que representam
tarefas relacionadas ao aprendizado de Git e GitHub.

Seu objetivo é:
- Criar uma issue para cada função.
- Implementar a função em uma branch específica.
- Fazer commit, criar tag e abrir Pull Request.
- Repetir o processo até concluir todas as funções.

Boa sorte e bons commits! 🚀
"""

def mostrar_mensagem_inicial():
    """
    Exibe uma mensagem de boas-vindas ao desafio.
    """
    print("Bem-vindo ao Desafio de Git!")
    return True

def listar_comandos_git_basicos():
    """
    Retorna uma lista com os principais comandos básicos do Git.
    Exemplo de saída:
    ["git init", "git add", "git commit", "git status", "git push"]
    """
    lista=["git init", "git add", "git commit", "git status", "git push"]
    print("\nComandos básicos de Git:")
    for comando in lista:
        print(comando)


def criar_mensagem_commit(funcao_nome):
    """
    Recebe o nome de uma função e retorna uma mensagem de commit padronizada.
    Exemplo:
    criar_mensagem_commit("listar_comandos_git_basicos") ->
    "Implementa função listar_comandos_git_basicos"
    """
    funcoes = [
        "mostrar_mensagem_inicial",
        "listar_comandos_git_basicos",
        "criar_mensagem_commit",
        "verificar_tag_valida",
        "gerar_relatorio_final"
    ]

    tags = [
        "V1.0.1 - Primeira versão estável",
        "V1.0.2 - Segunda versão estável",
        "V1.0.3 - Terceira versão estável",
        "V1.0.4 - Quarta versão estável",
        "V1.0.5 - Quinta versão estável"
    ]
    
    mensagens = [f"Função {f}" for f in funcoes]
    tags_versoes = [f"Tag {t}" for t in tags]

    result = [f"{m} - {t}" for m, t in zip(mensagens, tags_versoes)]

    print("\n".join(result))

def verificar_tag_valida(tag):
    """
    Verifica se uma tag está no formato 'vX.Y' (ex: v1.0, v2.1).
    Retorna True se o formato for válido, caso contrário False.
    """
    pass

def gerar_relatorio_final(funcoes_concluidas):
    """
    Recebe uma lista com os nomes das funções implementadas
    e retorna uma mensagem final do desafio.

    Exemplo:
    gerar_relatorio_final(["mostrar_mensagem_inicial", "listar_comandos_git_basicos"])
    ->
    "Desafio concluído! 2 funções implementadas com sucesso."
    """
    pass

mostrar_mensagem_inicial()
listar_comandos_git_basicos()
criar_mensagem_commit()