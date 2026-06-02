"""Mission Control - Global Solution 2026.1

Disciplina: SERS (Solucoes em Energias Renovaveis e Sustentaveis)
Monitoramento de sistemas energeticos em missao espacial experimental.
"""

import random

NOME_MISSAO = "Carina Teste"
NOME_EQUIPE = "Equipe 3G"

areas_monitoradas = [
    "Temperatura interna",
    "Comunicacao com a base",
    "Sistema de energia (bateria)",
    "Suporte de oxigenio",
    "Estabilidade operacional",
]

modulos_operacao = [
    "Painel Solar",
    "Bateria Principal",
    "Modulo de Comunicacao",
    "Habitat",
]

# guarda os ciclos ja analisados nesta execucao (para o relatorio final)
historico_ciclos = []


def gerar_dados_aleatorios():
    """Cria uma situacao aleatoria da missao (cada vez que rodar um ciclo)."""
    temperatura = random.randint(15, 42)
    comunicacao = random.randint(15, 100)
    bateria = random.randint(10, 100)
    oxigenio = random.randint(70, 100)
    estabilidade = random.randint(30, 100)
    solar = random.randint(40, 130)
    consumo = random.randint(35, 80)
    return temperatura, comunicacao, bateria, oxigenio, estabilidade, solar, consumo


def analisar_temperatura(valor):
    if valor < 18:
        return "ATENCAO", 1, "Temperatura abaixo do ideal"
    if valor <= 30:
        return "NORMAL", 0, "Temperatura estavel"
    if valor <= 35:
        return "ATENCAO", 1, "Temperatura elevada"
    return "CRITICO", 2, "Risco de superaquecimento"


def analisar_comunicacao(valor):
    if valor < 30:
        return "CRITICO", 2, "Comunicacao em nivel critico"
    if valor <= 59:
        return "ATENCAO", 1, "Comunicacao instavel"
    return "NORMAL", 0, "Comunicacao estavel"


def analisar_bateria(valor):
    if valor < 20:
        return "CRITICO", 2, "Bateria em nivel critico"
    if valor <= 49:
        return "ATENCAO", 1, "Bateria abaixo do recomendado"
    return "NORMAL", 0, "Energia estavel"


def analisar_oxigenio(valor):
    if valor < 80:
        return "CRITICO", 2, "Oxigenio em nivel critico"
    if valor <= 89:
        return "ATENCAO", 1, "Oxigenio abaixo do ideal"
    return "NORMAL", 0, "Oxigenio adequado"


def analisar_estabilidade(valor):
    if valor < 40:
        return "CRITICO", 2, "Estabilidade operacional critica"
    if valor <= 69:
        return "ATENCAO", 1, "Estabilidade operacional reduzida"
    return "NORMAL", 0, "Estabilidade operacional adequada"


def analisar_energia_solar(geracao, consumo):
    if geracao < consumo:
        return "CRITICO", 2, "Geracao solar menor que o consumo"
    if geracao < consumo + 15:
        return "ATENCAO", 1, "Margem de energia solar baixa"
    return "NORMAL", 0, "Energia solar suficiente"


def classificar_ciclo(pontos):
    if pontos <= 2:
        return "MISSAO ESTAVEL"
    if pontos <= 5:
        return "MISSAO EM ATENCAO"
    return "MISSAO CRITICA"


def analisar_tendencia(riscos):
    if len(riscos) < 2:
        return "Foram analisados poucos ciclos para definir tendencia."
    primeiro = riscos[0]
    ultimo = riscos[-1]
    if ultimo > primeiro:
        return "A missao apresentou tendencia de piora."
    if ultimo < primeiro:
        return "A missao apresentou tendencia de melhora."
    return "A missao permaneceu estavel em relacao ao inicio."


def identificar_area_mais_afetada(pontos_por_area):
    maior_pontuacao = max(pontos_por_area)
    indice = pontos_por_area.index(maior_pontuacao)
    return areas_monitoradas[indice], maior_pontuacao


def gerar_sugestoes(temperatura, comunicacao, bateria, oxigenio, estabilidade, solar, consumo, analises):
    """
    Para cada problema encontrado, diz O QUE FAZER para resolver.
    """
    sugestoes = []

    temp_status = analises[0][0]
    if temp_status == "ATENCAO" and temperatura < 18:
        sugestoes.append("Temperatura baixa: aumentar aquecimento do habitat e checar isolamento termico.")
    elif temp_status == "ATENCAO":
        sugestoes.append("Temperatura alta: aumentar ventilacao e reduzir uso de equipamentos que geram calor.")
    elif temp_status == "CRITICO":
        sugestoes.append("Temperatura critica: ligar resfriamento de emergencia e desligar modulos nao essenciais.")

    comm_status = analises[1][0]
    if comm_status == "ATENCAO":
        sugestoes.append("Comunicacao instavel: ajustar antena e reduzir interferencias no modulo de radio.")
    elif comm_status == "CRITICO":
        sugestoes.append("Comunicacao critica: trocar para antena reserva e enviar apenas dados essenciais.")

    bat_status = analises[2][0]
    if bat_status == "ATENCAO":
        sugestoes.append("Bateria baixa: ativar modo economia de energia e planejar recarga com painel solar.")
    elif bat_status == "CRITICO":
        sugestoes.append("Bateria critica: desligar sistemas nao essenciais e priorizar recarga imediata via solar.")

    oxi_status = analises[3][0]
    if oxi_status == "ATENCAO":
        sugestoes.append("Oxigenio baixo: verificar vazamentos e aumentar producao do sistema de suporte a vida.")
    elif oxi_status == "CRITICO":
        sugestoes.append("Oxigenio critico: acionar protocolo de emergencia e isolar area com perda de pressao.")

    est_status = analises[4][0]
    if est_status == "ATENCAO":
        sugestoes.append("Estabilidade reduzida: revisar sensores e evitar manobras bruscas na missao.")
    elif est_status == "CRITICO":
        sugestoes.append("Estabilidade critica: pausar operacoes arriscadas e estabilizar a nave antes de continuar.")

    solar_status = analises[5][0]
    if solar_status == "ATENCAO":
        sugestoes.append("Energia solar no limite: reorientar paineis solares para captar mais luz.")
    elif solar_status == "CRITICO":
        sugestoes.append("Energia solar insuficiente: reorientar paineis, reduzir consumo e usar bateria com cuidado.")

    if solar < consumo and solar_status != "CRITICO":
        sugestoes.append("Consumo maior que geracao: reduzir potencia dos modulos ate a solar voltar a cobrir a carga.")

    if bateria < 20 and bat_status != "CRITICO":
        sugestoes.append("Bateria muito baixa: interromper experimentos nao urgentes e recarregar com energia renovavel.")

    if len(sugestoes) == 0:
        sugestoes.append("Nenhum problema grave: manter monitoramento e seguir operacao normal.")

    return sugestoes


def montar_alertas(nomes, valores, unidades, analises):
    alertas = []
    for i in range(len(nomes)):
        status, pontos, descricao = analises[i]
        if status == "ATENCAO":
            alertas.append("ATENCAO - " + nomes[i] + ": " + str(valores[i]) + unidades[i] + " - " + descricao)
        if status == "CRITICO":
            alertas.append("CRITICO - " + nomes[i] + ": " + str(valores[i]) + unidades[i] + " - " + descricao)
    return alertas


def exibir_modulos(status_painel, status_bateria, status_comunicacao, status_habitat, solar, bateria):
    print("Status dos modulos da operacao:")
    print("  " + modulos_operacao[0] + ": " + status_painel + " | Geracao: " + str(solar) + " kW")
    print("  " + modulos_operacao[1] + ": " + status_bateria + " | Carga: " + str(bateria) + "%")
    print("  " + modulos_operacao[2] + ": " + status_comunicacao)
    print("  " + modulos_operacao[3] + ": " + status_habitat)


def exibir_alertas(alertas):
    print("Alertas automaticos:")
    if len(alertas) == 0:
        print("  Nenhum alerta neste ciclo.")
    else:
        for i in range(len(alertas)):
            print("  " + str(i + 1) + ". " + alertas[i])


def exibir_sugestoes(sugestoes):
    print("Sugestoes do que fazer para resolver os problemas:")
    print("-" * 60)
    for i in range(len(sugestoes)):
        print("  " + str(i + 1) + ". " + sugestoes[i])
    print("-" * 60)


def calcular_medias(historico):
    quantidade = len(historico)
    soma = [0, 0, 0, 0, 0]
    soma_solar = 0

    for item in historico:
        for i in range(5):
            soma[i] += item["dados"][i]
        soma_solar += item["solar"]

    medias = [s / quantidade for s in soma]
    media_solar = soma_solar / quantidade
    return medias, media_solar


def exibir_cabecalho():
    print("=" * 60)
    print("MISSION CONTROL")
    print("Monitoramento energetico - Disciplina SERS")
    print("=" * 60)
    print("Missao: " + NOME_MISSAO)
    print("Equipe: " + NOME_EQUIPE)
    print("=" * 60)


def gerar_relatorio_final(riscos, pontos_por_area):
    if len(historico_ciclos) == 0:
        print("Nenhum ciclo foi analisado ainda.")
        return

    medias, media_solar = calcular_medias(historico_ciclos)
    ciclo_mais_critico_indice = riscos.index(max(riscos))
    risco_medio = sum(riscos) / len(riscos)
    ciclos_criticos = sum(1 for r in riscos if r >= 6)
    area_mais_afetada, pontos_area = identificar_area_mais_afetada(pontos_por_area)
    classificacao_final = classificar_ciclo(round(risco_medio))
    tendencia = analisar_tendencia(riscos)

    print("=" * 60)
    print("RELATORIO FINAL DA MISSAO")
    print("=" * 60)
    print("Missao: " + NOME_MISSAO)
    print("Equipe: " + NOME_EQUIPE)
    print("Quantidade de ciclos analisados: " + str(len(historico_ciclos)))
    print("Media de temperatura: " + str(round(medias[0], 2)) + " C")
    print("Media de comunicacao: " + str(round(medias[1], 2)) + "%")
    print("Media de bateria: " + str(round(medias[2], 2)) + "%")
    print("Media de oxigenio: " + str(round(medias[3], 2)) + "%")
    print("Media de estabilidade: " + str(round(medias[4], 2)) + "%")
    print("Media de geracao solar: " + str(round(media_solar, 2)) + " kW")
    print("Ciclo mais critico: Ciclo " + str(ciclo_mais_critico_indice + 1))
    print("Maior pontuacao de risco: " + str(max(riscos)))
    print("Risco medio da missao: " + str(round(risco_medio, 2)))
    print("Quantidade de ciclos criticos: " + str(ciclos_criticos))
    print("Tendencia da missao:")
    print(tendencia)
    print("Pontuacao acumulada por area:")
    for i in range(len(areas_monitoradas)):
        print(areas_monitoradas[i] + ": " + str(pontos_por_area[i]) + " pontos")
    print("Area mais afetada:")
    print(area_mais_afetada + " (" + str(pontos_area) + " pontos)")
    print("Classificacao final da missao:")
    print(classificacao_final)


def analisar_um_ciclo(numero_ciclo, temperatura, comunicacao, bateria, oxigenio, estabilidade, solar, consumo):
    print("CICLO " + str(numero_ciclo) + " (dados aleatorios)")
    print("-" * 60)

    analises = [
        analisar_temperatura(temperatura),
        analisar_comunicacao(comunicacao),
        analisar_bateria(bateria),
        analisar_oxigenio(oxigenio),
        analisar_estabilidade(estabilidade),
        analisar_energia_solar(solar, consumo),
    ]

    valores = [temperatura, comunicacao, bateria, oxigenio, estabilidade, solar]
    nomes = ["Temperatura", "Comunicacao", "Bateria", "Oxigenio", "Estabilidade", "Geracao solar"]
    unidades = [" C", " %", " %", " %", " %", " kW"]

    pontos_ciclo = 0
    pontos_por_area = [0, 0, 0, 0, 0]

    print("Dados do ciclo:")
    for i in range(6):
        status, pontos, descricao = analises[i]
        if i < 5:
            pontos_por_area[i] = pontos
        pontos_ciclo += pontos
        print(nomes[i] + ": " + str(valores[i]) + unidades[i] + " | " + status + " | " + descricao)

    print("Potencia consumida: " + str(consumo) + " kW")

    status_painel = analises[5][0]
    status_habitat = analises[0][0]
    if analises[3][0] == "CRITICO" or analises[0][0] == "CRITICO":
        status_habitat = "CRITICO"
    elif analises[3][0] == "ATENCAO" or analises[0][0] == "ATENCAO":
        status_habitat = "ATENCAO"

    print()
    exibir_modulos(
        status_painel,
        analises[2][0],
        analises[1][0],
        status_habitat,
        solar,
        bateria,
    )
    print()

    alertas = montar_alertas(nomes, valores, unidades, analises)
    exibir_alertas(alertas)
    print()

    sugestoes = gerar_sugestoes(
        temperatura, comunicacao, bateria, oxigenio, estabilidade, solar, consumo, analises
    )
    exibir_sugestoes(sugestoes)
    print()

    classificacao = classificar_ciclo(pontos_ciclo)
    print("Pontuacao de risco do ciclo: " + str(pontos_ciclo))
    print("Classificacao do ciclo: " + classificacao)
    print()

    historico_ciclos.append({
        "dados": [temperatura, comunicacao, bateria, oxigenio, estabilidade],
        "solar": solar,
        "consumo": consumo,
    })

    return pontos_ciclo, pontos_por_area


def executar_monitoramento():
    exibir_cabecalho()
    print()
    print("Os dados de cada ciclo sao gerados aleatoriamente (random).")
    print()

    riscos = []
    pontos_total_por_area = [0, 0, 0, 0, 0]
    numero_ciclo = 0

    while True:
        print("Menu:")
        print("1 - Novo ciclo com situacao aleatoria")
        print("2 - Analisar 5 ciclos aleatorios seguidos")
        print("3 - Ver relatorio final dos ciclos ja analisados")
        print("0 - Sair")
        opcao = input("Digite a opcao: ")

        if opcao == "1":
            numero_ciclo += 1
            dados = gerar_dados_aleatorios()
            pontos, pontos_area = analisar_um_ciclo(numero_ciclo, *dados)
            riscos.append(pontos)
            for i in range(5):
                pontos_total_por_area[i] += pontos_area[i]
            print()

        elif opcao == "2":
            for _ in range(5):
                numero_ciclo += 1
                dados = gerar_dados_aleatorios()
                pontos, pontos_area = analisar_um_ciclo(numero_ciclo, *dados)
                riscos.append(pontos)
                for i in range(5):
                    pontos_total_por_area[i] += pontos_area[i]
                print()
            print("5 ciclos aleatorios concluidos.")
            print()

        elif opcao == "3":
            if len(riscos) == 0:
                print("Analise pelo menos 1 ciclo antes (opcao 1 ou 2).")
            else:
                gerar_relatorio_final(riscos, pontos_total_por_area)
            print()

        elif opcao == "0":
            print("Encerrando Mission Control.")
            break

        else:
            print("Opcao invalida.")
            print()


if __name__ == "__main__":
    executar_monitoramento()
