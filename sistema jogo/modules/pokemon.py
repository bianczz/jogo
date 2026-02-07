# Responsável por representar a criatura e controlar seu estado vital
class Pokemon:
    def __init__(self, nome, vida, poder, defesa):
        # Correção: Removidas as vírgulas ao final das linhas para evitar que os valores virem tuplas
        self.nome = nome
        self.vida = vida
        self.poder = poder
        self.defesa = defesa
        self.nivel = 1 

    def atacar(self, outro_pokemon):
        # 1. Pertence a esta classe? Sim, é uma ação base da criatura.
        # 2. Usa dados desta classe? Sim (self.poder).
        # 3. Mudar melhora? Não, o dano deve partir do objeto atacante.
        print(f"\n{self.nome} usa um ataque padrão em {outro_pokemon.nome}!")
        outro_pokemon.receber_dano(self.poder)

    def ataque_especial(self, outro_pokemon):
        # 1. Pertence a esta classe? Sim, define uma habilidade avançada do Pokemon.
        # 2. Usa dados desta classe? Sim (self.poder e self.nivel).
        # 3. Mudar melhora? Não, pois a força do especial depende dos atributos do próprio Pokemon.
        
        # Lógica: O especial dá 50% a mais de dano baseado no poder e nível
        dano_especial = self.poder * 1.5 + (self.nivel * 2)
        print(f"\n✨ {self.nome} USA ATAQUE ESPECIAL EM {outro_pokemon.nome}! ✨")
        outro_pokemon.receber_dano(dano_especial)

    def receber_dano(self, dano):
        # 1. Pertence a esta classe? Sim, o Pokemon é quem "sente" o dano.
        # 2. Usa dados desta classe? Sim (self.vida e self.defesa).
        # 3. Mudar melhora? Não, o controle da vida deve ser interno (encapsulamento).
        
        # Cálculo simples de defesa: reduz o dano baseado em 10% do valor de defesa
        dano_real = dano - (self.defesa * 0.1)
        if dano_real < 0: dano_real = 0
        
        self.vida -= dano_real
        if self.vida < 0:
            self.vida = 0
        print(f"{self.nome} recebeu {dano_real:.1f} de dano. Vida restante: {self.vida:.1f}")

    def mostrar_status(self):
        # 1. Pertence a esta classe? Sim, exibe o estado interno do objeto.
        # 2. Usa dados desta classe? Sim, todos os atributos.
        print(f"--- Status {self.nome} ---")
        print(f"Vida: {self.vida:.1f} | Poder: {self.poder} | Defesa: {self.defesa} | Nível: {self.nivel}")