from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List
from httpx import AsyncClient

class ProcessoSchema(BaseModel):
    id: int
    codigoMateria: int
    identificacao: str
    apelido: Optional[str] = None
    objetivo: str
    casaIdentificadora: str
    enteIdentificador: str
    tipoConteudo: str
    ementa: str
    tipoDocumento: str
    dataApresentacao: str
    autoria: str
    tramitando: str
    dataDeliberacao: Optional[str] = None
    siglaTipoDeliberacao: Optional[str] = None
    normaGerada: Optional[str] = None
    ultimaInformacaoAtualizada: str
    dataUltimaAtualizacao: datetime
    urlDocumento: str

class ProcessosResponse(BaseModel):
    processos: List[ProcessoSchema]

async def buscarProcessos(
    sigla: Optional[str] = None,
    numero: Optional[int] = None,
    ano: Optional[int] = None,
    dataInicioApresentacao: Optional[str] = None,
    dataFimApresentacao: Optional[str] = None,
    numdias: Optional[int] = None
) -> ProcessosResponse:
    baseUrl = "https://legis.senado.leg.br/dadosabertos/processo"
    
    params = {}
    if sigla is not None:
        params['sigla'] = sigla
    if numero is not None:
        params['numero'] = numero
    if ano is not None:
        params['ano'] = ano
    if dataInicioApresentacao is not None:
        params['dataInicioApresentacao'] = dataInicioApresentacao
    if dataFimApresentacao is not None:
        params['dataFimApresentacao'] = dataFimApresentacao
    if numdias is not None:
        params['numdias'] = numdias
    
    async with AsyncClient() as client:
        response = await client.get(baseUrl, params=params)
        response.raise_for_status()
        data = response.json()
        processos_response = ProcessosResponse(processos=data)
        return processos_response
    
    
    
    
if __name__ == "__main__":
    import asyncio

    async def main():
        processos = await buscarProcessos(sigla="PL", numdias=1)
        for processo in processos.processos:
            print(f"ID: {processo.id}, Identificação: {processo.identificacao}, Objetivo: {processo.objetivo}")

    asyncio.run(main())
