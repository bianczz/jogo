if __name__ == "__main__":
    # Criando objetos
    p1 = Pokemon("Pikachu", 100, 25, 10)
    p2 = Pokemon("Charmander", 110, 20, 12)
    
    mestre = Treinador("Ash", "Kanto")
    kanto = Regiao("Kanto")
    
    # Executando interações
    kanto.adicionar_treinador(mestre)
    mestre.capturar_pokemon(p1)
    mestre.capturar_pokemon(p2)
    
    p1.atacar(p2)
    p2.mostrar_status()
    
    mestre.listar_pokemon()