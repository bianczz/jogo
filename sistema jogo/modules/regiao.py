# Responsável por definir o ambiente onde os pokemons são encontrados
class Regiao:
    def __init__(self, nome: str):
        self.__nome = nome
        self.__treinadores = []

    def adicionar_treinador(self, treinador: Treinador):
        # Pertence à Região para manter o registro de quem está presente no local
        self.__treinadores.append(treinador)
        print(f"Treinador adicionado à região {self.__nome}.")

    def listar_treinadores(self):
        print(f"\nTreinadores na região {self.__nome}:")
        for t in self.__treinadores:
            # Acessando o atributo protegido/privado de forma didática
            print(f"- {t._Treinador__nome}")

