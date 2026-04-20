import json

def carica_menu(percorso: str) -> dict:
    try:
        with open(percorso, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        print("Errore: file non trovato.")
        return {}
    except json.JSONDecodeError:
        print("Errore: file JSON non valido.")
        return {}

def piatti_con_allergene(piatti: list, allergene: str) -> list:
    risultato = []
    allergene = allergene.lower()

    for piatto in piatti:
        allergeni_piatto = [a.lower() for a in piatto["allergeni"]]

        if allergene in allergeni_piatto:
            risultato.append(piatto)

    return risultato

def menu_a_rischio(menu_tipici: list, piatti_per_id: dict, allergene: str) -> list:
    risultato = []
    allergene = allergene.lower()

    for menu in menu_tipici:
        piatti_problematici = []

        for id_piatto in menu["composizione"]:
            piatto = piatti_per_id[id_piatto]

            allergeni_piatto = [a.lower() for a in piatto["allergeni"]]

            if allergene in allergeni_piatto:
                piatti_problematici.append(piatto)

        if piatti_problematici:
            risultato.append((menu, piatti_problematici))

    return risultato

def main():
    dati = carica_menu("menu_sakura.json")

    if not dati:
        return

    allergene = input("Inserisci un allergene: ")

    piatti = dati["piatti"]
    menu_tipici = dati["menu_tipici"]

    # indice veloce
    piatti_per_id = {p["id"]: p for p in piatti}

    piatti_rischio = piatti_con_allergene(piatti, allergene)
    menu_rischio = menu_a_rischio(menu_tipici, piatti_per_id, allergene)

    # STAMPA
    print("\n=== PIATTI DA EVITARE ===")
    if not piatti_rischio:
        print("  Nessun piatto contiene questo allergene.")
    else:
        for p in piatti_rischio:
            print(f'  • {p["nome"]} ({p["categoria"]}) — allergeni: {", ".join(p["allergeni"])}')

    print("\n=== MENU TIPICI DA EVITARE ===")
    if not menu_rischio:


        print("  Nessun menu contiene questo allergene.")
    else:
        for menu, piatti_prob in menu_rischio:
            nomi = [p["nome"] for p in piatti_prob]
            print(f'  • {menu["nome"]} (€{menu["prezzo"]})')
            print(f'      piatti problematici: {", ".join(nomi)}')

if __name__ == "__main__":
    main()


