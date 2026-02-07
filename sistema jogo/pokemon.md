1. Qual é o contexto do mundo (o que acontece nele)?
Treinadores viajam por diferentes rergiões buscando batalhar e capturar os Pokemons mais fortes para completar sua coleção

2. Quais são as entidades principais que existem nesse sistema?
Pokemons, Treinador, Região

3. Quais informações mudam durante a execução do sistema?
A Vida do Pokemon, inventario do pokemon e treinador e o estado de captura. 

4. O que não pode acontecer de forma alguma (regras do mundo)?
Não pode empatar, precisa chegar até a vida 0, um treinador não pode capturar um Pokemon que já foi capturado/derrotado  

5. Quando o sistema pode ser considerado finalizado?
Quando chega na vida 0 e o Pokemon é capturado pelo treinador

3.1

1. Qual classe deve impedir isso?
Classe Pokemon
2. Qual atributo não pode ser acessado diretamente?
A vida
3. Onde deve ficar a validação?
No método receber dano
4. Qual método deve controlar essa mudança?
Receber dano

4

Ataque / Ataque Especial / Defesa

4.2
isso pode acontecer através da sobrescrita de método.

5.
1. Como esse sistema seria feito sem classes?
acontece de forma procedural, onde precisamos criar e armazenar dados dos pokemons em variaveis soltas e listas, uso de funções isoladas para receber dano por exemplo e pra cada treinador e pokemon seria necessário criar novas listas e variaveis.
2. Onde Orientação a Objetos ajudou?
encapsular ajudou a proteger a vida e a manter a "regra de negócio" e também ajudou na coesão pois cada classe ficou com uma responsabilidade única
3. Onde ela complicou?
o código acabou ficando mais "longo", pois devemos separar cada coisa no seu lugar e também ao final precisamos de um arquivo "main" onde importamos métodos de outras classes.
4. O que independe da linguagem usada?
a lógica do problema se mantem a mesma independente da linguagem e a estrutura segue um padrão similar