# GS-SERS — Global Solution 2026.1

Projeto da disciplina **SERS** (Soluções em Energias Renováveis e Sustentáveis).

Baseado no projeto **Mission Control** do grupo, adaptado para o tema de monitoramento de **sistemas energéticos** em missão espacial experimental.

## Integrantes
- Gabriel Camarosani Gouvea Gonçalves da Silva — RM: 569189 — Turma: 1CCPG
- Gabriel Carvalho Nascimento — RM: 571381 — Turma: 1CCPG
- Guilherme Cedro Pardal Teixeira — RM: 571050 — Turma: 1CCPG

## Nome da missão
Carina teste

## Nome da equipe
Equipe 3G

## O que o sistema faz (requisitos da GS)

| Requisito | Como foi feito |
|-----------|----------------|
| Dados simulados (temperatura, comunicação, energia, módulos) | Lista `dados_missao` + `geracao_solar_kw` + `potencia_consumo_kw` |
| Alertas automáticos | Função `montar_alertas` + `exibir_alertas` |
| Decisões automatizadas | Função `gerar_recomendacao` + `exibir_acoes_automaticas` |
| Visualização clara | Saída organizada por ciclo no terminal |

## Conceitos de energia e sustentabilidade

- **Painel solar**: geração renovável em kW (`geracao_solar_kw`)
- **Potência**: consumo instantâneo em kW (`potencia_consumo_kw`)
- **Bateria**: armazenamento de energia (%)
- Comparação solar vs consumo para avaliar sustentabilidade da missão

## Como executar

No PyCharm ou terminal:

```bash
python mission_control.py
```

### Menu

- **1** — gera **um ciclo aleatório** (cada execução muda os números)
- **2** — gera **5 ciclos aleatórios** seguidos
- **3** — mostra o **relatório final** dos ciclos já analisados
- **0** — sair

Em cada ciclo o programa mostra: dados, alertas e **sugestões do que fazer** para resolver cada problema.
