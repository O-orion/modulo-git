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


def criar_mensagem_commit():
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
        "V1.0 - Primeira versão estável",
        "V2.0 - Segunda versão estável",
        "V3.0 - Terceira versão estável",
        "V4.0 - Quarta versão estável",
        "V5.0 - Quinta versão estável"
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
    if not tag.startswith('v'):
        print("Tag inválida")
        return

    partes = tag[1:].split('.')

    if len(partes) not in (2, 3):
        print("Tag inválida")
        return

    for parte in partes:
        if not parte.isdigit():
            print("Tag inválida")
            return

    print("Tag válida")

def gerar_relatorio_final(funcoes_concluidas):
    """
    Recebe uma lista com os nomes das funções implementadas
    e retorna uma mensagem final do desafio.

    Exemplo:
    gerar_relatorio_final(["mostrar_mensagem_inicial", "listar_comandos_git_basicos"])
    ->
    "Desafio concluído! 2 funções implementadas com sucesso."
    """
    quantidade = len(funcoes_concluidas)

    lista_funcoes = ", ".join(funcoes_concluidas)

    mensagem = f"Desafio concluído! {quantidade} funções implementadas com sucesso: {lista_funcoes}."
    return mensagem

mostrar_mensagem_inicial()
listar_comandos_git_basicos()
criar_mensagem_commit()
verificar_tag_valida("v1.0")
verificar_tag_valida("va.0")
verificar_tag_valida("v3.0")
verificar_tag_valida("v4.0")
verificar_tag_valida("v5.0")

resultado = gerar_relatorio_final(["mostrar_mensagem_inicial", "listar_comandos_git_basicos", "criar_mensagem_commit", "verificar_tag_valida"])
print (resultado)