import itertools

# ====================== PARTIE 1 : RÉDUCTION SAT → SUBSETSUM ======================

def sat_to_subsetsum(F):
    """ 
    Entrée : F est une liste de clauses, chaque clause est une liste de littéraux.
             Ex: [ ["x1", "~x2"], ["~x1", "x3"] ]
    
    Sortie : (S, T, variables, F) où :
             S = liste d'entiers (l'ensemble pour SUBSETSUM)
             T = entier (la cible)
             variables = liste des variables dans l'ordre
             F = formule originale (pour référence)
    """
    # Extraire toutes les variables
    variables_set = set()
    for clause in F:
        for lit in clause:
            var = lit.replace("~", "")
            variables_set.add(var)
    
    variables = sorted(variables_set, key=lambda x: int(x[1:]) if x[1:].isdigit() else x)
    n = len(variables)  # nombre de variables
    m = len(F)          # nombre de clauses
    total_digits = n + m
    
    # Dictionnaire pour accéder rapidement à l'index d'une variable
    var_index = {var: i for i, var in enumerate(variables)}
    
    # Construire les nombres
    S = []
    
    # Pour chaque variable x_i
    for i, var in enumerate(variables):
        a = [0] * total_digits  # nombre pour x_i = vrai
        b = [0] * total_digits  # nombre pour x_i = faux
        
        a[i] = 1
        b[i] = 1
        
        # Remplir les chiffres correspondant aux clauses
        for j, clause in enumerate(F):
            if var in clause:           # x_i apparaît positif dans C_j
                a[n + j] = 1
            if f"~{var}" in clause:     # ~x_i apparaît dans C_j
                b[n + j] = 1
        
        S.append(int(''.join(map(str, a))))
        S.append(int(''.join(map(str, b))))
    
    # Pour chaque clause C_j
    for j in range(m):
        c = [0] * total_digits  # nombre avec 1 à la position clause
        d = [0] * total_digits  # nombre avec 2 à la position clause
        
        c[n + j] = 1
        d[n + j] = 2
        
        S.append(int(''.join(map(str, c))))
        S.append(int(''.join(map(str, d))))
    
    # Construire la cible T
    T_digits = [1] * n + [3] * m
    T = int(''.join(map(str, T_digits)))
    
    return S, T, variables, F

# ====================== PARTIE 2 : CONVERSION DES SOLUTIONS ======================

def sat_solution_to_subsetsum(S, T, variables, sat_assignment, F):
    """ 
    Entrée : 
        S, T, variables : sortie de sat_to_subsetsum
        sat_assignment : dict {variable: bool} ou liste de booléens dans l'ordre des variables
        F : formule SAT originale (liste de clauses)
    
    Sortie : liste d'indices des éléments de S à sélectionner pour obtenir la somme T
    """
    n = len(variables)
    m = len(F)
    
    # Normaliser l'affectation SAT
    if isinstance(sat_assignment, dict):
        assignment = [sat_assignment.get(var, False) for var in variables]
    else:
        assignment = sat_assignment  # supposé être dans le bon ordre
    
    selected_indices = []
    
    # Pour chaque variable, choisir a_i ou b_i selon l'affectation
    for i, var in enumerate(variables):
        if assignment[i]:  # x_i = vrai
            selected_indices.append(2 * i)      # a_i
        else:              # x_i = faux
            selected_indices.append(2 * i + 1)  # b_i
    
    # pour chaque clause sélectionner c_j et/ou d_j
    # pour atteindre exactement 3 dans chaque colonne de clause
    base_offset = 2 * n  # indices après les nombres de variables
    
    for j in range(m):
        # Compter combien de littéraux vrais dans cette clause avec l'affectation actuelle
        count_true = 0
        for i, var in enumerate(variables):
            var_in_clause_pos = var in F[j]
            var_in_clause_neg = f"~{var}" in F[j]
            
            if var_in_clause_pos and assignment[i]:
                count_true += 1
            if var_in_clause_neg and not assignment[i]:
                count_true += 1
        
        # Sélectionner c_j et d_j pour atteindre 3
        if count_true >= 1:
            # Si au moins 1 littéral vrai, on peut compléter avec c_j et d_j
            selected_indices.append(base_offset + 2 * j)     # c_j (vaut 1)
            selected_indices.append(base_offset + 2 * j + 1) # d_j (vaut 2)
        else:
            # Clause non satisfaite - ne devrait pas arriver si c'est une vraie solution SAT
            raise ValueError(f"Clause {j} non satisfaite avec l'affectation donnée")
    
    return selected_indices


def subsetsum_solution_to_sat(S, T, variables, selected_indices, F=None):
    """ 
    Entrée :
        S, T, variables : sortie de sat_to_subsetsum
        selected_indices : liste d'indices d'éléments de S à sélectionner
        F : formule SAT originale (optionnelle, pour vérification)
    
    Sortie : dict {variable: bool} représentant l'affectation SAT
    """
    n = len(variables)
    assignment = {}
    
    # Récupérer les nombres sélectionnés
    selected_numbers = [S[i] for i in selected_indices]
    
    # Vérifier que la somme est correcte (optionnel)
    if sum(selected_numbers) != T:
        print("Attention : la somme ne correspond pas à T")
    
    # Pour chaque variable, voir si a_i ou b_i est sélectionné
    for i in range(n):
        a_idx = 2 * i
        b_idx = 2 * i + 1
        
        a_selected = a_idx in selected_indices
        b_selected = b_idx in selected_indices
        
        if a_selected and not b_selected:
            assignment[variables[i]] = True   # x_i = vrai
        elif b_selected and not a_selected:
            assignment[variables[i]] = False  # x_i = faux
        elif a_selected and b_selected:
            print(f"Attention : a_{i} et b_{i} sélectionnés, affectation ambiguë")
            assignment[variables[i]] = True  # choix arbitraire
        else:
            print(f"Attention : ni a_{i} ni b_{i} sélectionnés")
            assignment[variables[i]] = True  # choix par défaut
    
    # Vérifier si la formule est fournie
    if F is not None:
        is_sat, clause = verify_sat_solution(F, assignment)
        if not is_sat:
            print(f"Attention : l'affectation ne satisfait pas la formule (clause {clause})")
    
    return assignment


# ====================== PARTIE 3 : VÉRIFICATION ======================

def verify_sat_solution(F, assignment):
    """
    Vérifie si une affectation satisfait une formule SAT.
    """
    for j, clause in enumerate(F):
        clause_satisfied = False
        for lit in clause:
            var = lit.replace("~", "")
            value = assignment.get(var, False)
            
            if "~" in lit:  # littéral négatif
                if not value:
                    clause_satisfied = True
                    break
            else:  # littéral positif
                if value:
                    clause_satisfied = True
                    break
        
        if not clause_satisfied:
            return False, f"C{j+1}: {' ∨ '.join(clause)}"
    
    return True, None


def verify_subsetsum_solution(S, T, selected_indices):
    """
    Vérifie si les indices sélectionnés forment une solution SUBSETSUM.
    """
    total = sum(S[i] for i in selected_indices)
    return total == T

# ====================== PARTIE 4 : EXEMPLE ET TESTS ======================

if __name__ == "__main__":
    print("=== TEST DE LA RÉDUCTION SAT → SUBSETSUM ===\n")
    
    # Exemple 1 : Formule SAT simple
    F1 = [
        ["x1", "~x2"],      # x1 ∨ ¬x2
        ["~x1", "x3"],      # ¬x1 ∨ x3
        ["x2", "x3"]        # x2 ∨ x3
    ]
    
    print("Formule SAT F1 :")
    for i, clause in enumerate(F1):
        print(f"  C{i+1}: {' ∨ '.join(clause)}")
    print()
    
    # Réduction
    S1, T1, vars1, F1_orig = sat_to_subsetsum(F1)
    
    print(f"Variables : {vars1}")
    print(f"Nombre d'éléments dans S : {len(S1)}")
    print(f"Cible T : {T1}")
    print(f"Taille de S (bits) : {sum(len(str(x)) for x in S1)}")
    print()
    
    # Solution SAT connue pour F1
    sat_solution1 = {"x1": True, "x2": True, "x3": True}
    print(f"Solution SAT connue : {sat_solution1}")
    
    # Vérifier la solution SAT
    is_sat, failed_clause = verify_sat_solution(F1, sat_solution1)
    print(f"La solution satisfait F1 : {is_sat}")
    if not is_sat:
        print(f"Clause non satisfaite : {failed_clause}")
    print()
    
    # Convertir en solution SUBSETSUM
    indices1 = sat_solution_to_subsetsum(S1, T1, vars1, sat_solution1, F1)
    print(f"Indices sélectionnés dans S : {sorted(indices1)}")
    
    # Vérifier la solution SUBSETSUM
    is_ss = verify_subsetsum_solution(S1, T1, indices1)
    print(f"La sélection est une solution SUBSETSUM : {is_ss}")
    
    if is_ss:
        print(f"Somme obtenue : {sum(S1[i] for i in indices1)}")
        print(f"Cible T : {T1}")
    
    # Convertir en arrière en SAT
    recovered_assignment = subsetsum_solution_to_sat(S1, T1, vars1, indices1, F1)
    print(f"Affectation SAT récupérée : {recovered_assignment}")
    
    # Vérifier à nouveau
    is_sat2, _ = verify_sat_solution(F1, recovered_assignment)
    print(f"L'affectation récupérée satisfait F1 : {is_sat2}")
    
    print("\n" + "="*50 + "\n")
    
    # Exemple 2 : Formule non satisfaisable
    F2 = [
        ["x1"],
        ["~x1"]
    ]
    
    print("Formule SAT F2 (non satisfaisable) :")
    for i, clause in enumerate(F2):
        print(f"  C{i+1}: {' ∨ '.join(clause)}")
    
    S2, T2, vars2, F2_orig = sat_to_subsetsum(F2)
    print(f"Taille de S2 : {len(S2)} éléments")
    print(f"Cible T2 : {T2}")
    
    # Essayer de trouver une solution par force brute (petite instance)
    print("\nRecherche exhaustive d'une solution SUBSETSUM...")
    found = False
    n = len(S2)
    
    # Pour les petites instances seulement
    if n <= 20:
        for r in range(1, n+1):
            for combo in itertools.combinations(range(n), r):
                if sum(S2[i] for i in combo) == T2:
                    print(f"Solution trouvée : {combo}")
                    found = True
                    
                    # Vérifier la solution
                    assignment = subsetsum_solution_to_sat(S2, T2, vars2, combo, F2)
                    print(f"Affectation SAT correspondante : {assignment}")
                    
                    break
            if found:
                break
        
        if not found:
            print("Aucune solution SUBSETSUM trouvée (cohérent avec SAT non satisfaisable)")
    else:
        print("Instance trop grande pour la recherche exhaustive")
    
    print("\n=== FIN DES TESTS ===")