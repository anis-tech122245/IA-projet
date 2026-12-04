import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split


VARIABLES = ["weight", "horsepower", "displacement"]
TARGET = "conso_l100km"


def train_ai(path="cars.csv"):
    
    cars = pd.read_csv(path)
    X = cars[VARIABLES]
    y = cars[TARGET]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42)

    modele = LinearRegression()
    modele.fit(X_train, y_train)

    
    test = cars.loc[X_test.index]
    return modele, test


def read_propositions(text):

    text = text.strip().replace(",", ".")
    try:
        value = float(text)
    except ValueError:
        return None
   
    if value > 0 and value < float("inf"):
        return value
    return None


def compare(proposition_player, proposition_ai, real_value):

    ecart_player = abs(proposition_player - real_value)
    ecart_ai = abs(proposition_ai - real_value)
    if ecart_player < ecart_ai:
        return "player"
    if ecart_ai < ecart_player:
        return "ai"
    return "draw"


def play_game(modele, test, nb_rounds=5):
  
    cars = test.sample(nb_rounds)
    score_player = 0
    score_ai = 0
    errors_player = []
    errors_ai = []

    print("=== La Juste Conso contre l'IA ===")
    print(f"{nb_rounds} voitures, le plus proche de la vraie consommation marque le point.\n")

   
    for numero, (_, car) in enumerate(cars.iterrows(), start=1):
        
        print(f"Manche {numero} : {car['name'].title()} ({car['year']}) - "
              f"{car['weight']} kg, {car['horsepower']} ch, {car['displacement']} cm3")
        proposition_player = read_propositions(input("Votre estimation (L/100 km) : "))
        while proposition_player is None:
            print("  Entrez un nombre strictement positif, par exemple 8,5.")
            proposition_player = read_propositions(input("Votre estimation (L/100 km) : "))

        
        proposition_ai = modele.predict(pd.DataFrame([car[VARIABLES]]))[0]
        real_value = car[TARGET]

        
        winner = compare(proposition_player, proposition_ai, real_value)
        if winner == "player":
            score_player = score_player + 1
            texte_gagnant = "vous"
        elif winner == "ai":
            score_ai = score_ai + 1
            texte_gagnant = "ia"
        else:
            texte_gagnant = "égalité"

        errors_player.append(abs(proposition_player - real_value))
        errors_ai.append(abs(proposition_ai - real_value))

        print(f"  Vraie conso : {real_value:.1f} | Vous : {proposition_player:.1f} | "
              f"IA : {proposition_ai:.1f} -> gagnant : {texte_gagnant}")
        print(f"  Score : vous {score_player} - {score_ai} IA\n")

    
    print("Partie terminée !")
    print(f"Votre erreur moyenne : {sum(errors_player) / len(errors_player):.2f} L/100 km")
    print(f"Erreur moyenne de l'IA : {sum(errors_ai) / len(errors_ai):.2f} L/100 km")
    if score_player > score_ai:
        print("Bravo, vous avez battu l'IA !")
    elif score_ai > score_player:
        print("L'IA a gagné cette fois.")
    else:
        print("Match nul !")


if __name__ == "__main__":
    modele, test = train_ai()
    play_game(modele, test)
