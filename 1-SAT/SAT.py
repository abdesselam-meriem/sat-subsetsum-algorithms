import time
import tracemalloc
import random

# ==================================================
# 1. Vérificateur SAT
# ==================================================

def verifier_sat(formule, assignment):
    """
    Vérifie si une affectation satisfait (ou ne contredit pas)
    une formule SAT en CNF.

    assignment[i] = True / False / None
    """
    for clause in formule:
        clause_satisfaite = False
        clause_indeterminee = False

        for literal in clause:
            var = abs(literal)
            valeur = assignment[var]

            if valeur is None:
                clause_indeterminee = True
            elif (literal > 0 and valeur) or (literal < 0 and not valeur):
                clause_satisfaite = True
                break

        # Clause fausse uniquement si tous les littéraux sont faux
        if not clause_satisfaite and not clause_indeterminee:
            return False

    return True


# ==================================================
# 2. Solveur SAT par backtracking
# ==================================================

def solve_sat(formule, assignment, var=1):
    """
    Solveur SAT naïf par backtracking.
    """
    if var == len(assignment):
        return assignment if verifier_sat(formule, assignment) else None

    if assignment[var] is not None:
        return solve_sat(formule, assignment, var + 1)

    # Essai avec vrai puis faux
    for valeur in [True, False]:
        assignment[var] = valeur
        if verifier_sat(formule, assignment):
            resultat = solve_sat(formule, assignment, var + 1)
            if resultat is not None:
                return resultat

    assignment[var] = None
    return None


# ==================================================
# 3. Génération d’instances SAT simples
# ==================================================

def generer_instance_sat(n, m):
    """
    Génère une formule CNF aléatoire.
    n : nombre de variables
    m : nombre de clauses
    """
    formule = []

    for _ in range(m):
        taille_clause = random.randint(1, 3)
        clause = []

        for _ in range(taille_clause):
            var = random.randint(1, n)
            literal = var if random.choice([True, False]) else -var
            clause.append(literal)

        formule.append(clause)

    return formule


# ==================================================
# 4. Analyse de la complexité pratique
# ==================================================

def analyser_complexite(n):
    """
    Mesure le temps et la mémoire pour une instance SAT.
    """
    m = n * 2  # nombre de clauses proportionnel à n
    formule = generer_instance_sat(n, m)
    assignment = [None] * (n + 1)

    # Mesure mémoire
    tracemalloc.start()

    start_time = time.time()
    solution = solve_sat(formule, assignment)
    end_time = time.time()

    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return {
        "variables": n,
        "temps": end_time - start_time,
        "memoire_kb": peak / 1024,
        "sat": solution is not None
    }


# ==================================================
# 5. Exemple d’exécution
# ==================================================

if __name__ == "__main__":

    # Exemple du rapport
    formule = [
        [1, -2],
        [-1, 3],
        [2, 3]
    ]

    n = 3
    assignment = [None] * (n + 1)

    solution = solve_sat(formule, assignment)

    if solution:
        print("Formule SAT")
        for i in range(1, n + 1):
            print(f"x{i} =", solution[i])
    else:
        print("Formule UNSAT")

    print("\nAnalyse de la complexité pratique :")
    for n in [5, 10, 15, 20]:
        resultat = analyser_complexite(n)
        print(resultat)
