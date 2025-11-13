import random

tipos = ["goblin", "esqueleto" "ronaldo" "cabeça de cebola"]
encontro = ["caverna escura", "floresta assombrada", "ruínas"]

monstro_dict = {
    "tipos": random.choice(tipos),
    "local": random.choice(encontro),
    "vida": random.randint(10, 50),
    "ataque": random.randint(1, 8)
}

print(f"tipo: {monstro_dict['tipos']}")
print(f"local: {monstro_dict['local']}")
print(f"vida: {monstro_dict['vida']}")
print(f"ataque: {monstro_dict['ataque']}")
