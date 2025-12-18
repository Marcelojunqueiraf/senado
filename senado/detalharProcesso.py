from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List
from httpx import AsyncClient

class IdentificacaoExterna(BaseModel):
    identificacao: Optional[str] = None
    sigla: Optional[str] = None
    numero: Optional[int] = None
    ano: Optional[int] = None
    siglaEnte: Optional[str] = None
    nomeEnte: Optional[str] = None

class Conteudo(BaseModel):
    id: Optional[int] = None
    idTipo: Optional[int] = None
    siglaTipo: Optional[str] = None
    tipo: Optional[str] = None
    ementa: Optional[str] = None
    explicacaoEmenta: Optional[str] = None
    tipoNormaIndicada: Optional[str] = None
    codigoAssuntoEspecifico: Optional[int] = None
    assuntoEspecifico: Optional[str] = None
    codigoAssuntoGeral: Optional[int] = None
    assuntoGeral: Optional[str] = None

class Autoria(BaseModel):
    autor: Optional[str] = None
    sexo: Optional[str] = None
    siglaTipo: Optional[str] = None
    descricaoTipo: Optional[str] = None
    ordem: Optional[int] = None
    outrosAutoresNaoInformados: Optional[str] = None
    codigoParlamentar: Optional[int] = None
    uf: Optional[str] = None
    siglaPartido: Optional[str] = None
    partido: Optional[str] = None
    siglaCargo: Optional[str] = None
    cargo: Optional[str] = None
    idEnte: Optional[int] = None
    siglaEnte: Optional[str] = None
    casaEnte: Optional[str] = None
    ente: Optional[str] = None

class Documento(BaseModel):
    id: Optional[int] = None
    siglaTipo: Optional[str] = None
    tipo: Optional[str] = None
    data: Optional[datetime] = None
    dataPublicacao: Optional[datetime] = None
    dataApresentacao: Optional[datetime] = None
    dataLeitura: Optional[datetime] = None
    casaLeitura: Optional[str] = None
    indexacao: Optional[str] = None
    url: Optional[str] = None
    autoria: Optional[List[Autoria]] = None
    resumoAutoria: Optional[str] = None

class Classificacao(BaseModel):
    codigo: Optional[int] = None
    descricao: Optional[str] = None
    descricaoHierarquia: Optional[str] = None

class Colegiado(BaseModel):
    codigo: Optional[int] = None
    casa: Optional[str] = None
    sigla: Optional[str] = None
    nome: Optional[str] = None

class ComissaoMpv(BaseModel):
    codigo: Optional[int] = None
    casa: Optional[str] = None
    sigla: Optional[str] = None
    nome: Optional[str] = None

class ProcessoApensado(BaseModel):
    id: Optional[int] = None
    identificacao: Optional[str] = None
    tramitando: Optional[str] = None
    tipoApensamento: Optional[str] = None
    dataApensamento: Optional[datetime] = None
    dataDesapensamento: Optional[datetime] = None

class OutroNumero(BaseModel):
    idOutroProcesso: Optional[int] = None
    sigla: Optional[str] = None
    numero: Optional[int] = None
    ano: Optional[int] = None
    tramitando: Optional[str] = None
    externaAoCongresso: Optional[str] = None
    casaIdentificadora: Optional[str] = None
    siglaEnteIdentificador: Optional[str] = None
    enteIdentificador: Optional[str] = None

class ProcessoRelacionado(BaseModel):
    idOutroProcesso: Optional[int] = None
    tipoRelacao: Optional[str] = None
    sigla: Optional[str] = None
    numero: Optional[int] = None
    ano: Optional[int] = None
    tramitando: Optional[str] = None
    casaIdentificadora: Optional[str] = None
    siglaEnteIdentificador: Optional[str] = None
    enteIdentificador: Optional[str] = None

class EncontroLegislativo(BaseModel):
    id: Optional[int] = None
    numero: Optional[int] = None
    data: Optional[datetime] = None
    casa: Optional[str] = None
    tipo: Optional[str] = None
    descricao: Optional[str] = None
    colegiado: Optional[Colegiado] = None

class UnidadeDestinataria(BaseModel):
    ordem: Optional[int] = None
    tipoAnaliseDeliberacao: Optional[str] = None
    observacao: Optional[str] = None
    colegiado: Optional[Colegiado] = None

class Providencia(BaseModel):
    id: Optional[int] = None
    tipo: Optional[str] = None
    descricao: Optional[str] = None
    ordem: Optional[int] = None
    analiseTempo: Optional[str] = None
    analiseConteudo: Optional[str] = None
    reexame: Optional[str] = None
    unidadesDestinatarias: Optional[List[UnidadeDestinataria]] = None

class Despacho(BaseModel):
    id: Optional[int] = None
    data: Optional[datetime] = None
    siglaTipoMotivacao: Optional[str] = None
    tipoMotivacao: Optional[str] = None
    cancelado: Optional[str] = None
    encontroLegislativo: Optional[EncontroLegislativo] = None
    providencias: Optional[List[Providencia]] = None

class ItemCalendario(BaseModel):
    papelItem: Optional[str] = None
    descricaoItem: Optional[str] = None
    fundamentoLegal: Optional[str] = None
    prazoProrrogado: Optional[str] = None
    inicio: Optional[datetime] = None
    fim: Optional[datetime] = None
    expectativaEvento: Optional[datetime] = None
    eventoOcorrido: Optional[datetime] = None

class Situacao(BaseModel):
    idTipo: Optional[int] = None
    sigla: Optional[str] = None
    descricao: Optional[str] = None
    inicio: Optional[datetime] = None
    fim: Optional[datetime] = None

class EnteAdministrativo(BaseModel):
    id: Optional[int] = None
    casa: Optional[str] = None
    sigla: Optional[str] = None
    nome: Optional[str] = None

class DocumentoAssociado(BaseModel):
    id: Optional[int] = None
    tipo: Optional[str] = None
    siglaTipo: Optional[str] = None
    identificacao: Optional[str] = None
    descricao: Optional[str] = None
    data: Optional[datetime] = None
    autoria: Optional[str] = None
    url: Optional[str] = None

class InformeLegislativo(BaseModel):
    id: Optional[int] = None
    data: Optional[datetime] = None
    colegiado: Optional[Colegiado] = None
    enteAdministrativo: Optional[EnteAdministrativo] = None
    descricao: Optional[str] = None
    idSituacaoIniciada: Optional[int] = None
    siglaSituacaoIniciada: Optional[str] = None
    documentosAssociados: Optional[List[DocumentoAssociado]] = None

class Ente(BaseModel):
    id: Optional[int] = None
    casa: Optional[str] = None
    sigla: Optional[str] = None
    nome: Optional[str] = None

class Movimentacao(BaseModel):
    id: Optional[int] = None
    dataEnvio: Optional[datetime] = None
    enteOrigem: Optional[Ente] = None
    dataRecebimento: Optional[datetime] = None
    enteDestino: Optional[Ente] = None
    colegiadoDestino: Optional[Colegiado] = None

class Autuacao(BaseModel):
    numero: Optional[int] = None
    descricao: Optional[str] = None
    codigoColegiadoControleAtual: Optional[int] = None
    casaColegiadoControleAtual: Optional[str] = None
    siglaColegiadoControleAtual: Optional[str] = None
    nomeColegiadoControleAtual: Optional[str] = None
    idEnteControleAtual: Optional[int] = None
    siglaEnteControleAtual: Optional[str] = None
    nomeEnteControleAtual: Optional[str] = None
    situacoes: Optional[List[Situacao]] = None
    informesLegislativos: Optional[List[InformeLegislativo]] = None
    movimentacoes: Optional[List[Movimentacao]] = None

class MateriaApreciada(BaseModel):
    sigla: Optional[str] = None
    numero: Optional[int] = None
    ano: Optional[int] = None

class OrdemDoDia(BaseModel):
    codigoSessao: Optional[int] = None
    dataSessao: Optional[datetime] = None
    casaSessao: Optional[str] = None
    codigoSessaoLegislativa: Optional[int] = None
    siglaTipoSessao: Optional[str] = None
    numeroSessao: Optional[int] = None
    tipoApreciacao: Optional[str] = None
    resultado: Optional[str] = None
    materiaApreciada: Optional[MateriaApreciada] = None

class Deliberacao(BaseModel):
    data: Optional[datetime] = None
    siglaTipo: Optional[str] = None
    tipoDeliberacao: Optional[str] = None
    idDestino: Optional[int] = None
    siglaDestino: Optional[str] = None
    destino: Optional[str] = None

class DeliberacaoMpv(BaseModel):
    descricaoEvento: Optional[str] = None
    dataEvento: Optional[datetime] = None
    identificacaoDocumentoAprovado: Optional[str] = None
    descricaoResultado: Optional[str] = None

class NormaGerada(BaseModel):
    codigo: Optional[int] = None
    siglaTipo: Optional[str] = None
    tipo: Optional[str] = None
    numero: Optional[int] = None
    anoAssinatura: Optional[int] = None
    dataAssinatura: Optional[datetime] = None
    observacao: Optional[str] = None
    descricao: Optional[str] = None
    dataPublicacao: Optional[datetime] = None
    siglaVeiculoPublicacao: Optional[str] = None
    veiculoPublicacao: Optional[str] = None

class DetalharProcessoResponse(BaseModel):
    id: Optional[int] = None
    codigoMateria: Optional[int] = None
    identificacao: Optional[str] = None
    sigla: Optional[str] = None
    descricaoSigla: Optional[str] = None
    numero: Optional[str] = None
    ano: Optional[int] = None
    numeroRepublicacaoMpv: Optional[int] = None
    apelido: Optional[str] = None
    objetivo: Optional[str] = None
    casaIdentificadora: Optional[str] = None
    siglaEnteIdentificador: Optional[str] = None
    identificacaoExterna: Optional[IdentificacaoExterna] = None
    conteudo: Optional[Conteudo] = None
    documento: Optional[Documento] = None
    tramitando: Optional[str] = None
    classificacoes: Optional[List[Classificacao]] = None
    observacao: Optional[str] = None
    autoriaIniciativa: Optional[List[Autoria]] = None
    idProcessoCasaInicial: Optional[int] = None
    identificacaoProcessoInicial: Optional[str] = None
    dataDocumentoInicial: Optional[datetime] = None
    siglaCasaIniciadora: Optional[str] = None
    comissaoMpv: Optional[ComissaoMpv] = None
    processosApensados: Optional[List[ProcessoApensado]] = None
    apensadoA: Optional[List[ProcessoApensado]] = None
    outrosNumeros: Optional[List[OutroNumero]] = None
    processosRelacionados: Optional[List[ProcessoRelacionado]] = None
    despachos: Optional[List[Despacho]] = None
    siglaTipoCalendario: Optional[str] = None
    fundamentoLegalCalendario: Optional[str] = None
    descricaoCalendario: Optional[str] = None
    dataInicioCalendario: Optional[datetime] = None
    idDocumentoCalendario: Optional[int] = None
    itensCalendario: Optional[List[ItemCalendario]] = None
    autuacoes: Optional[List[Autuacao]] = None
    ordensDoDia: Optional[List[OrdemDoDia]] = None
    deliberacao: Optional[Deliberacao] = None
    deliberacoesMpv: Optional[List[DeliberacaoMpv]] = None
    normaGerada: Optional[NormaGerada] = None
    ultimaInformacaoAtualizada: Optional[str] = None
    dthUltimaAtualizacao: Optional[datetime] = None

def fix_empty_dict_strings(obj):
    if isinstance(obj, dict):
        for k, v in list(obj.items()):
            if v == '{}' or v == '[]':
                obj[k] = {}
            elif isinstance(v, dict) or isinstance(v, list):
                obj[k] = fix_empty_dict_strings(v)
    elif isinstance(obj, list):
        obj = [fix_empty_dict_strings(item) for item in obj]
    return obj

async def detalharProcesso(
    id: int
) -> DetalharProcessoResponse:
    baseUrl = f"https://legis.senado.leg.br/dadosabertos/processo/{id}"
    
    async with AsyncClient() as client:
        response = await client.get(baseUrl)
        response.raise_for_status()
        data = response.json()
        data = fix_empty_dict_strings(data)
        detalhar_processo_response = DetalharProcessoResponse(**data)
        return detalhar_processo_response
    
    
if __name__ == "__main__":
    import asyncio

    async def main():
        processos = await detalharProcesso(id=1449240)  # Replace 123 with an actual process ID
        print(f"ID: {processos.id}, Identificação: {processos.identificacao}, Objetivo: {processos.objetivo}")
        
    asyncio.run(main())
