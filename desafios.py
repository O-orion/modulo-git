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
import re

def mostrar_mensagem_inicial():
    """
    Exibe uma mensagem de boas-vindas ao desafio.
    Retorno esperado: string com a mensagem "Bem-vindo ao Desafio de Git!"
    """
    mensagem = "Bem-vindo ao Desafio de Git!"
    print(mensagem)
    return mensagem

mostrar_mensagem_inicial ()
pass

def listar_comandos_git_basicos():
    """
    Retorna uma lista com os principais comandos básicos do Git e seus significados.
    """
    comandos = [
        "git init — inicia um novo repositório Git",
        "git add — adiciona arquivos à área de stage",
        "git commit — salva as alterações com uma mensagem",
        "git status — mostra o estado atual do repositório",
        "git push — envia commits para o repositório remoto",
        "git pull — atualiza o repositório local com mudanças remotas",
        "git branch — lista ou cria novas branches",
        "git checkout — muda de branch ou restaura arquivos",
        "git merge — une alterações de branches diferentes",
        "git clone — copia um repositório remoto para o local"
    ]
    
    print("\nComandos Git básicos:")
    for comando in comandos:
        print(f"- {comando}")
    return comandos

listar_comandos_git_basicos()
pass

def criar_mensagem_commit(funcao_nome):
    """
    Recebe o nome de uma função e retorna uma mensagem de commit padronizada.
    Exemplo:
    criar_mensagem_commit("listar_comandos_git_basicos") ->
    "Implementa função listar_comandos_git_basicos"
    """
    mensagem_commit = f"Implementa função {funcao_nome}"
    print(mensagem_commit)
    return mensagem_commit


criar_mensagem_commit("listar_comandos_git_basicos")
criar_mensagem_commit("mostrar_mensagem_inicial")

pass

def verificar_tag_valida(tag):
    """
    Verifica se uma tag está no formato 'vX.Y' (ex: v1.0, v2.1).
    Retorna True se o formato for válido, caso contrário False.
    """
    padrao = r"^v\d+\.\d+$"  # começa com 'v', seguido de números, ponto e números (ex: v1.0)
    if re.match(padrao, tag):
        print(f"A tag '{tag}' é válida ✅")
        return True
    else:
        print(f"A tag '{tag}' é inválida ❌")
        return False


# Exemplos de teste
verificar_tag_valida("v1.0")   # ✅
verificar_tag_valida("v2.5")   # ✅
verificar_tag_valida("1.0")    # ❌ (sem o 'v')
verificar_tag_valida("v1")     # ❌ (sem o '.Y')
verificar_tag_valida("v1.0.0") # ❌ (formato diferente)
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
    total = len(funcoes_concluidas)
    mensagem = f"Desafio concluído! {total} função{'s' if total != 1 else ''} implementada{'s' if total != 1 else ''} com sucesso."
    print(mensagem)
    return mensagem


# Exemplo de execução
gerar_relatorio_final(["mostrar_mensagem_inicial", "listar_comandos_git_basicos"])
pass