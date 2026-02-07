# Responsável por gerenciar o pokemon capturado e as conquistas do treinador
class Treinador:
    def __init__(self, nome, regiao):
        self.__nome = nome
        self._regiao = regiao
        self.pokemons_capturados = []

    def capturar_pokemon(self, pokemon: Pokemon):
        # Pertence ao Treinador pois a lista de capturados é um atributo dele
        self.pokemons_capturados.append(pokemon)
        print(f"O treinador {self.__nome} capturou {pokemon.nome}!")

    def listar_pokemon(self):
        # Pertence aqui pois gerencia a coleção de objetos do Treinador
        print(f"\nPokémons de {self.__nome}:")
        for p in self.pokemons_capturados:
            print(f"- {p.nome} (Vida: {p.vida}, Poder: {p.poder})")