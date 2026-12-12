
#   Author  :   h4ppyXD
#   Github  :   https://github.com/h4ppyXD
#   Data    :   11/12/2026





import asyncio
import json
import time
from dataclasses import asdict, dataclass
from datetime import datetime
from typing import Any

import requests


@dataclass
class Cotacao:
    """Representa os dados normalizados de uma cotação."""

    codigo: str
    sucesso: bool
    moeda: str = ""
    compra: float = 0.0
    venda: float = 0.0
    atualizacao: str = ""
    erro: str = ""


class MonitorCotacoes:
    """Gerencia a consulta assíncrona e o armazenamento de cotações."""

    def __init__(
        self,
        moedas: list[str],
        base_url: str = "https://economia.awesomeapi.com.br/json/last",
        arquivo_saida: str = "historico_cotacoes.json",
        timeout: int = 10,
    ) -> None:
        self.moedas = moedas
        self.base_url = base_url
        self.arquivo_saida = arquivo_saida
        self.timeout = timeout
        self.headers = {"User-Agent": "MonitorCotacoesPython/1.0"}

    def _requisicao_sincrona(self, par_moeda: str) -> dict[str, Any]:
        """Executa a requisição HTTP GET de forma síncrona."""
        url = f"{self.base_url}/{par_moeda}"
        resposta = requests.get(url, headers=self.headers, timeout=self.timeout)
        resposta.raise_for_status()
        return resposta.json()

    async def buscar_cotacao(self, par_moeda: str) -> Cotacao:
        """Busca e instancia uma Cotacao de forma assíncrona."""
        try:
            dados_brutos = await asyncio.to_thread(self._requisicao_sincrona, par_moeda)
            chave_api = par_moeda.replace("-", "")
            info = dados_brutos[chave_api]

            return Cotacao(
                codigo=par_moeda,
                sucesso=True,
                moeda=info["name"],
                compra=float(info["bid"]),
                venda=float(info["ask"]),
                atualizacao=info["create_date"],
            )
        except requests.exceptions.RequestException as erro:
            return Cotacao(codigo=par_moeda, sucesso=False, erro=f"Falha de rede: {erro}")
        except KeyError:
            return Cotacao(codigo=par_moeda, sucesso=False, erro="Payload inesperado da API")

    def salvar_json(self, resultados: list[Cotacao]) -> None:
        """Filtra as cotações válidas e persiste em formato JSON."""
        validos = [asdict(item) for item in resultados if item.sucesso]

        relatorio = {
            "data_consulta": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "total_consultado": len(validos),
            "cotacoes": validos,
        }

        with open(self.arquivo_saida, "w", encoding="utf-8") as arquivo:
            json.dump(relatorio, arquivo, indent=4, ensure_ascii=False)

    def exibir_terminal(self, resultados: list[Cotacao], tempo_total: float) -> None:
        """Exibe os resultados formatados no console."""
        print("\n" + "=" * 45)
        print("       MONITOR DE COTAÇÕES EM TEMPO REAL")
        print("=" * 45)

        for item in resultados:
            if item.sucesso:
                print(f"Moeda: {item.moeda}")
                print(f"  Compra: R$ {item.compra:.2f} | Venda: R$ {item.venda:.2f}")
                print(f"  Atualizado em: {item.atualizacao}")
            else:
                print(f"Erro ao consultar {item.codigo}: {item.erro}")
            print("-" * 45)

        print(f"Consultas finalizadas em {tempo_total:.2f} segundos.")

    async def executar(self) -> None:
        """Orquestra a execução completa do monitoramento."""
        print("Iniciando busca assíncrona de cotações...")
        inicio = time.perf_counter()

        tarefas = [self.buscar_cotacao(moeda) for moeda in self.moedas]
        resultados = await asyncio.gather(*tarefas)

        tempo_total = time.perf_counter() - inicio

        self.exibir_terminal(resultados, tempo_total)
        self.salvar_json(resultados)
        print(f"Arquivo '{self.arquivo_saida}' atualizado com sucesso!\n")


if __name__ == "__main__":
    moedas_alvo = ["USD-BRL", "EUR-BRL", "BTC-BRL"]
    monitor = MonitorCotacoes(moedas=moedas_alvo)
    asyncio.run(monitor.executar())
