import uuid
from dataclasses import dataclass, field
from typing import Optional
import pytest

CATEGORIAS = ["saúde", "transporte", "segurança"]

@dataclass
class Reclamacao:

    categoria: str
    descricao: str
    localizacao: str
    id: int
 
    def __str__(self):
        return (
            f"\n{'─'*50}\n"
            f"  ID      : #{self.id:04d}\n"
            f"  Categoria   : {self.categoria.capitalize()}\n"
            f"  Localização : {self.localizacao}\n"
            f"  Descrição   : {self.descricao}\n"
            f"{'─'*50}"
        )

reclamacoes: list[Reclamacao] = []
_contador = 0  
 
def _proximo_id() -> int:
    global _contador
    _contador += 1
    return _contador

def criar_reclamacao(categoria: str, descricao: str, localizacao: str) -> Reclamacao:
    """Cria uma reclamação (sem entrada do usuário)."""
    reclamacao = Reclamacao(
        id=_proximo_id(),
        categoria=categoria,
        descricao=descricao,
        localizacao=localizacao,
    )
    reclamacoes.append(reclamacao)
    return reclamacao

def registrar_reclamacao() -> Reclamacao:
    """Coleta dados do usuário e registra uma nova reclamação."""
    print("\n=== Nova Reclamação ===")
 
    # Escolha de categoria
    print("\nCategorias disponíveis:")
    for i, cat in enumerate(CATEGORIAS, 1):
        print(f"  {i}. {cat.capitalize()}")
 
    while True:
        opcao = input("Escolha a categoria (1-3): ").strip()
        if opcao in {"1", "2", "3"}:
            categoria = CATEGORIAS[int(opcao) - 1]
            break
        print("Opção inválida. Digite 1, 2 ou 3.")
 
    # Descrição livre
    descricao = input("\nDescreva sua reclamação:\n> ").strip()
    while not descricao:
        print("A descrição não pode estar em branco.")
        descricao = input("> ").strip()
 
    # Localização livre
    localizacao = input("\nLocalização (bairro, rua, ponto de referência...):\n> ").strip()
    while not localizacao:
        print("A localização não pode estar em branco.")
        localizacao = input("> ").strip()
 
    reclamacao = Reclamacao(
        id=0,
        categoria=categoria,
        descricao=descricao,
        localizacao=localizacao,
    )
    print(f"\n✅ Reclamação registrada com sucesso! Número: #{reclamacao.id:04d}")
    criar_reclamacao(reclamacao.categoria, reclamacao.descricao, reclamacao.localizacao)    
 
def buscar_reclamacoes(filtro_categoria: Optional[str] = None) -> list[Reclamacao]:
    """Retorna lista de reclamações (sem print)."""
    if filtro_categoria:
        return [r for r in reclamacoes if r.categoria == filtro_categoria.lower()]
    return reclamacoes

def listar_reclamacoes(filtro_categoria: Optional[str] = None):
    """Lista todas as reclamações, com filtro opcional por categoria."""
    lista = reclamacoes
    buscar_reclamacoes(filtro_categoria)
 
    if not lista:
        print("\nNenhuma reclamação encontrada.")
        return
 
    titulo = f"Reclamações — {filtro_categoria.capitalize()}" if filtro_categoria else "Todas as Reclamações"
    print(f"\n=== {titulo} ({len(lista)} registro(s)) ===")
    for r in lista:
        print(r)

def buscar_por_id(id: int) -> Optional[Reclamacao]:
    """Busca uma reclamação pelo número."""
    for r in reclamacoes:
        if r.id == id:
            return r
    return None

MENU = """
╔══════════════════════════════════╗
║   Sistema de Ouvidoria           ║
╠══════════════════════════════════╣
║  1. Registrar reclamação         ║
║  2. Listar todas as reclamações  ║
║  3. Filtrar por categoria        ║
║  4. Buscar por ID                ║
║  0. Sair                         ║
╚══════════════════════════════════╝
"""

def menu():
    while True:
        print(MENU)
        opcao = input("Escolha uma opção: ").strip()
 
        if opcao == "1":
            registrar_reclamacao()
 
        elif opcao == "2":
            listar_reclamacoes()
 
        elif opcao == "3":
            print("\nCategorias: 1-Saúde  2-Transporte  3-Segurança")
            cat_op = input("Escolha (1-3): ").strip()
            if cat_op in {"1", "2", "3"}:
                listar_reclamacoes(CATEGORIAS[int(cat_op) - 1])
            else:
                print("Opção inválida.")
 
        elif opcao == "4":
            try:
                num = int(input("Digite o número da reclamação: ").strip())
                resultado = buscar_por_id(num)
                if resultado:
                    print(resultado)
                else:
                    print(f"Reclamação #{num:04d} não encontrada.")
            except ValueError:
                print("Digite um número válido.")
 
        elif opcao == "0":
            print("\nSistema encerrado. Até logo!\n")
            break
 
        else:
            print("Opção inválida. Tente novamente.")
 
if __name__ == "__main__":
    menu()