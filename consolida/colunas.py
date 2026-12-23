from consolida.conversao import chave

SINONIMOS = {
    "data": {"data", "data da venda", "data venda", "dt venda", "dia", "data emissao", "data de emissao", "dt emissao"},
    "produto": {"produto", "descricao", "descricao do produto", "nome do produto", "item", "mercadoria"},
    "categoria": {"categoria", "grupo", "departamento", "secao"},
    "quantidade": {"quantidade", "qtd", "qtde", "quant", "quantidade vendida", "qtd vendida", "qtde vendida"},
    "preco": {
        "preco", "preco unitario", "preco unit", "preco de venda", "preco venda", "valor unit", "valor unitario",
        "vl unit", "vl unitario", "vlr unit", "vlr unitario", "vr unit", "vr unitario",
    },
    "desconto": {"desconto", "valor desconto", "valor do desconto", "vl desconto", "vlr desconto", "vr desconto"},
    "total": {"total", "valor total", "vl total", "vlr total", "vr total", "total da venda"},
    "loja": {"loja", "filial", "unidade"},
}  # fmt: skip
OBRIGATORIAS = {"data", "produto", "quantidade", "preco"}
LINHAS_PROCURADAS = 20

_POR_NOME = {nome: campo for campo, nomes in SINONIMOS.items() for nome in nomes}


def mapear(cabecalho: list) -> dict[str, int]:
    """Campo -> indice da coluna. Se o nome aparece duas vezes, vale a primeira."""
    mapa: dict[str, int] = {}
    for indice, valor in enumerate(cabecalho):
        campo = _POR_NOME.get(chave(valor))
        if campo and campo not in mapa:
            mapa[campo] = indice
    return mapa


def achar_cabecalho(linhas: list) -> tuple[int, dict[str, int]] | None:
    # tem planilha com titulo e linhas em branco antes do cabecalho
    for numero, linha in enumerate(linhas[:LINHAS_PROCURADAS]):
        mapa = mapear(linha)
        if OBRIGATORIAS <= mapa.keys():
            return numero, mapa
    return None
