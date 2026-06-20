import Projeto
import pytest

@pytest.fixture(autouse=True)
def limpar_dados():
    """Limpa dados antes de cada teste."""
    Projeto.reclamacoes.clear()
    Projeto._contador = 0
    yield
    Projeto.reclamacoes.clear()
    Projeto._contador = 0

def test_criar_reclamacao():
    rec = Projeto.criar_reclamacao("Produto", "Produto com defeito", "Loja A")
    assert rec.id == len(Projeto.reclamacoes)
    assert rec.categoria == "Produto"
    assert rec.descricao == "Produto com defeito"
    assert rec.localizacao == "Loja A"

def test_buscar_por_id():
    """Testa busca por ID."""
    Projeto.criar_reclamacao("transporte", "Ônibus lotado", "Zona Sul")
    resultado = Projeto.buscar_por_id(1)
    assert resultado is not None
    assert resultado.descricao == "Ônibus lotado"

def test_buscar_por_id_inexistente():
    """Testa busca de ID que não existe."""
    resultado = Projeto.buscar_por_id(999)
    assert resultado is None

def test_buscar_reclamacoes():
    """Testa listagem."""
    Projeto.criar_reclamacao("saúde", "Teste 1", "Local 1")
    Projeto.criar_reclamacao("transporte", "Teste 2", "Local 2")
    assert len(Projeto.buscar_reclamacoes()) == 2

def test_filtrar_por_categoria():
    """Testa filtro por categoria."""
    Projeto.criar_reclamacao("saúde", "Teste 1", "Local 1")
    Projeto.criar_reclamacao("transporte", "Teste 2", "Local 2")
    resultado = Projeto.buscar_reclamacoes("saúde")
    assert len(resultado) == 1
    assert resultado[0].categoria == "saúde"