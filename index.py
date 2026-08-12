class Ambiente:
    def __init__(self, celulas):
        self.celulas = list(celulas)
        self.posicao = 0
        self.consumo = 0

    def notar(self):
        return {
            "sujo": self.celulas[self.posicao],
            "parede_direita": self.posicao == len(self.celulas) - 1,
        }

    def executa(self, acao):
        self.consumo += 1

        if acao == "limpar":
            self.celulas[self.posicao] = False
        elif acao == "mover_direita":
            if self.posicao < len(self.celulas) - 1:
                self.posicao += 1
        elif acao == "mover_esquerda":
            if self.posicao > 0:
                self.posicao -= 1

    def desempenho(self):
        limpas = sum(1 for c in self.celulas if not c)
        return limpas * 10 - self.consumo


def agente_simples(percepcao):
    if percepcao["sujo"]:
        return "limpar"

    if percepcao["parede_direita"]:
        return "mover_esquerda"

    return "mover_direita"


if __name__ == "__main__":
    ambiente = Ambiente([True, False, True, True, False])

    for passo in range(20):
        percepcao = ambiente.notar()
        acao = agente_simples(percepcao)
        ambiente.executa(acao)

        print(
            f"Passo {passo}: {percepcao}, {acao}, "
            f"Desempenho: {ambiente.desempenho()}"
        )

    print(f"Desempenho final: {ambiente.desempenho()}")