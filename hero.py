import random

tipos = ["humano", "elfo", "anão", "meio-orc", "gnomo"]
classes = ["guerreiro", "mago", "ladino", "clérigo", "barbaro"]

nomes_inicio = ["carlos", "emanuel", "antedeguemon", "ronaldo", "raí"]
nomes_fim = ["aiai", "vai descendo", "justin timberlake", "mamao"]

print(" BEM VINDO A FORJA DE HERÓIS")
print("Estamos criando um novo aventureiro")

raca_heroi = random.choice(tipos)
classe_heroi = random.choice(classes)
nome_heroi = f"{random.choice(nomes_inicio)}{random.choice(nomes_fim)}"

itens = ["poção de cura", "adaga", "escudo", "maçã", "mapa antigo"]
mochila = []

for i in range(3):
    mochila.append(random.choice(itens))

ficha = {
    "nome": nome_heroi,
    "raça": raca_heroi,
    "classe": classe_heroi,
    "força": random.randint(3, 18),
    "inteligencia": random.randint(3, 18),
    "destreza": random.randint(3, 18),
    "carisma": random.randint(3, 18),
    "itens": mochila
}

print("\n --- FICHA PRONTA ---")
print(f"nome: {ficha ['nome']}")
print(f"itens: {ficha ['itens']}")
print(f"tipo: {ficha ['raça']}")
print(f"classe: {ficha ['classe']}")
print(f"força: {ficha ['força']}")
print(f"inteligencia: {ficha ['inteligencia']}")
print(f"destreza: {ficha ['destreza']}")
print(f"carisma: {ficha ['carisma']}")
