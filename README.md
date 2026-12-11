# Monitor de Cotações Assíncrono

Script em Python para consultar cotações de moedas em tempo real (Dólar, Euro e Bitcoin) via [AwesomeAPI](https://awesomeapi.com.br), estruturado com Programação Orientada a Objetos e exportação automática para JSON.

## Como funciona e decisões técnicas

* **Programação Orientada a Objetos (POO):** Toda a configuração e o fluxo de execução ficam encapsulados na classe `MonitorCotacoes`, facilitando a manutenção e reutilização do código.
* **Dados estruturados com `@dataclass`:** Uso da classe `Cotacao` para padronizar os dados retornados pela API, evitando dicionários soltos e erros de chave.
* **Requisições paralelas (`AsyncIO` + `to_thread`):** Como a biblioteca `requests` é bloqueante, utilizei `asyncio.to_thread` junto com `asyncio.gather` para buscar todas as moedas ao mesmo tempo (levando menos de 0,5s).
* **Tratamento de erros:** Captura falhas de conexão (`RequestException`) e mudanças inesperadas na resposta da API (`KeyError`), garantindo que o erro em uma moeda não trave as outras.

## Tecnologias

* Python 3.10+
* AsyncIO
* Requests
* Dataclasses / Typing

## Como rodar na sua máquina

1. Clone o repositório:
   ```bash
   git clone https://github.com/h4ppyXD/monitor-cotacoes-async.git
   cd monitor-cotacoes-async
   ```

2. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

3. Execute o script:
   ```bash
   python monitor_cotacoes.py
   ```

## Exemplo de saída no terminal

```text
Iniciando busca assíncrona de cotações...

=============================================
       MONITOR DE COTAÇÕES EM TEMPO REAL
=============================================
Moeda: Dólar Americano/Real Brasileiro
  Compra: R$ 5.78 | Venda: R$ 5.78
  Atualizado em: 2026-12-10 19:30:07
---------------------------------------------
Moeda: Euro/Real Brasileiro
  Compra: R$ 6.22 | Venda: R$ 6.23
  Atualizado em: 2026-12-11 02:35:33
---------------------------------------------
Moeda: Bitcoin/Real Brasileiro
  Compra: R$ 270874.00 | Venda: R$ 270875.00
  Atualizado em: 2026-12-11 02:34:35
---------------------------------------------
Consultas finalizadas em 0.46 segundos.
Arquivo 'historico_cotacoes.json' atualizado com sucesso!
```

## Exemplo do arquivo gerado (`historico_cotacoes.json`)

```json
{
    "data_consulta": "2026-12-11 02:35:33",
    "total_consultado": 3,
    "cotacoes": [
        {
            "codigo": "USD-BRL",
            "sucesso": true,
            "moeda": "Dólar Americano/Real Brasileiro",
            "compra": 5.78,
            "venda": 5.78,
            "atualizacao": "2026-12-10 19:30:07",
            "erro": ""
        }
    ]
}
```
