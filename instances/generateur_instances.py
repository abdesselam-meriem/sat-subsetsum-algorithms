"""
GÉNÉRATEUR D'INSTANCES - Projet Algorithmique et Complexité
Benchmarks & Tests - Master Informatique Visuelle
"""

import random
import os

# ========== GRAINE FIXE POUR LA REPRODUCTIBILITÉ ==========
RANDOM_SEED = 20241225  # Date fixe pour consistance
random.seed(RANDOM_SEED)

# ==================== FONCTIONS DE BASE ====================
def creer_formule_sat(nb_variables, nb_clauses, pour_3sat=False):
    """
    Génère une instance SAT/3-SAT aléatoire en forme normale conjonctive
    
    Args:
        nb_variables: nombre de variables booléennes
        nb_clauses: nombre de clauses
        pour_3sat: True pour 3-SAT (clauses à 3 littéraux), False pour SAT
    
    Returns:
        Liste de clauses, chaque clause est une liste de littéraux
    """
    clauses = []
    
    for _ in range(nb_clauses):
        if pour_3sat:
            longueur = 3  # 3-SAT : clauses à exactement 3 littéraux
        else:
            longueur = random.randint(1, 3)  # SAT : clauses de 1 à 3 littéraux
        
        # Sélection aléatoire de variables distinctes
        variables = random.sample(range(1, nb_variables + 1), longueur)
        clause = []
        
        for var in variables:
            # Négation aléatoire (50% de chance)
            if random.random() < 0.5:
                clause.append(f"¬x{var}")
            else:
                clause.append(f"x{var}")
        
        clauses.append(clause)
    
    return clauses

def sauvegarder_sat(clauses, nom_fichier):
    """
    Sauvegarde une formule SAT/3-SAT dans un fichier texte
    
    Format:
        # Commentaires
        (x1 OU ¬x2 OU x3)
        (¬x4 OU x5)
        ...
    """
    with open(nom_fichier, 'w', encoding='utf-8') as f:
        f.write(f"# Instance SAT/3-SAT - {len(clauses)} clauses\n")
        for clause in clauses:
            f.write("(" + " OU ".join(clause) + ")\n")
        f.write("# Fin de l'instance\n")

def creer_subsetsum(nb_nombres, max_valeur=100):
    """
    Génère une instance SUBSETSUM aléatoire
    
    Args:
        nb_nombres: taille de l'ensemble
        max_valeur: valeur maximale des entiers
    
    Returns:
        (liste_nombres, cible)
    """
    nombres = [random.randint(1, max_valeur) for _ in range(nb_nombres)]
    
    # 70% d'instances satisfaisables, 30% potentiellement insatisfaisables
    if random.random() < 0.7:
        # Créer une cible atteignable
        sous_ensemble = random.sample(nombres, random.randint(1, nb_nombres))
        cible = sum(sous_ensemble)
    else:
        # Cible aléatoire (potentiellement impossible)
        cible = random.randint(1, max_valeur * 2)
    
    return nombres, cible

def sauvegarder_subsetsum(nombres, cible, nom_fichier):
    """
    Sauvegarde une instance SUBSETSUM dans un fichier texte
    
    Format:
        # Cible : T
        # Nombre d'éléments : n
        # Nombres :
        a1
        a2
        ...
    """
    with open(nom_fichier, 'w', encoding='utf-8') as f:
        f.write(f"# Cible : {cible}\n")
        f.write(f"# Nombre d'éléments : {len(nombres)}\n")
        f.write("# Nombres :\n")
        for nb in nombres:
            f.write(f"{nb}\n")
        f.write(f"# Somme totale : {sum(nombres)}\n")

# ==================== GÉNÉRATION DES INSTANCES ====================
def generer_instances_completes():
    """
    Génère l'ensemble complet des instances de test pour l'analyse empirique
    """
    print("="*60)
    print("GÉNÉRATEUR D'INSTANCES - Projet Algorithmique et Complexité")
    print(f"Graine aléatoire fixe : {RANDOM_SEED}")
    print("="*60)
    
    # Création des répertoires de sortie
    repertoires = [
        "01_SAT_Instances",
        "02_3SAT_Instances", 
        "03_SUBSETSUM_Instances",
        "04_Instances_Difficiles"
    ]
    
    print("\n📁 Création des répertoires...")
    for repertoire in repertoires:
        if not os.path.exists(repertoire):
            os.makedirs(repertoire)
            print(f"   ✅ {repertoire}/")
    
    print("\n" + "="*60)
    print("PHASE 1 : INSTANCES SAT")
    print("="*60)
    
    # Configuration des instances SAT
    configurations_sat = [
        (5, 10, "très petite"),
        (8, 16, "petite"),
        (10, 20, "moyenne"),
        (12, 24, "moyenne+"),
        (15, 30, "grande"),
        (20, 40, "très grande")
    ]
    
    print("\n🔧 Génération des instances SAT...")
    for idx, (nb_vars, nb_clauses, taille) in enumerate(configurations_sat, 1):
        instance = creer_formule_sat(nb_vars, nb_clauses, pour_3sat=False)
        fichier = f"01_SAT_Instances/SAT_{idx:02d}_{taille}_v{nb_vars}_c{nb_clauses}.txt"
        sauvegarder_sat(instance, fichier)
        print(f"   Instance {idx:02d} : {nb_vars} variables, {nb_clauses} clauses ({taille})")
    
    print("\n" + "="*60)
    print("PHASE 2 : INSTANCES 3-SAT")
    print("="*60)
    
    print("\n🔧 Génération des instances 3-SAT...")
    for idx, (nb_vars, nb_clauses, taille) in enumerate(configurations_sat, 1):
        instance = creer_formule_sat(nb_vars, nb_clauses, pour_3sat=True)
        fichier = f"02_3SAT_Instances/3SAT_{idx:02d}_{taille}_v{nb_vars}_c{nb_clauses}.txt"
        sauvegarder_sat(instance, fichier)
        print(f"   Instance {idx:02d} : {nb_vars} variables, {nb_clauses} clauses 3-SAT")
    
    print("\n" + "="*60)
    print("PHASE 3 : INSTANCES SUBSETSUM")
    print("="*60)
    
    # Configuration des instances SUBSETSUM
    tailles_subsetsum = [
        (5, "très petite"),
        (8, "petite"),
        (10, "moyenne"),
        (12, "moyenne+"),
        (15, "grande"),
        (18, "grande+"),
        (20, "très grande")
    ]
    
    print("\n🔧 Génération des instances SUBSETSUM...")
    for idx, (taille, description) in enumerate(tailles_subsetsum, 1):
        nombres, cible = creer_subsetsum(taille)
        fichier = f"03_SUBSETSUM_Instances/SUBSETSUM_{idx:02d}_{description}_n{taille}_t{cible}.txt"
        sauvegarder_subsetsum(nombres, cible, fichier)
        print(f"   Instance {idx:02d} : {taille} éléments, cible = {cible} ({description})")
    
    print("\n" + "="*60)
    print("PHASE 4 : INSTANCES SPÉCIALES ET DIFFICILES")
    print("="*60)
    
    print("\n⚠️  Génération des instances de test avancées...")
    
    # 1. Instance SAT probablement insatisfiable
    print("   1. Instance SAT probablement insatisfiable...")
    clauses_contradictoires = []
    for _ in range(10):
        clauses_contradictoires.append(['x1', 'x2', 'x3'])
        clauses_contradictoires.append(['¬x1', '¬x2', '¬x3'])
    sauvegarder_sat(clauses_contradictoires, 
                    "04_Instances_Difficiles/SAT_Contradiction_10x2.txt")
    
    # 2. Instance SUBSETSUM impossible (nombres pairs, cible impaire)
    print("   2. Instance SUBSETSUM théoriquement impossible...")
    nombres_pairs = [2, 4, 6, 8, 10, 12, 14, 16]
    sauvegarder_subsetsum(nombres_pairs, 33, 
                         "04_Instances_Difficiles/SUBSETSUM_Impossible_Pairs.txt")
    
    # 3. Grande instance 3-SAT
    print("   3. Grande instance 3-SAT pour test de performance...")
    instance_grande = creer_formule_sat(25, 50, pour_3sat=True)
    sauvegarder_sat(instance_grande, 
                   "04_Instances_Difficiles/3SAT_Large_25v_50c.txt")
    
    # 4. Instance SUBSETSUM avec solutions multiples
    print("   4. Instance SUBSETSUM avec solutions multiples...")
    nombres_multiples = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    sauvegarder_subsetsum(nombres_multiples, 15, 
                         "04_Instances_Difficiles/SUBSETSUM_Multiple_Solutions.txt")
    
    print("\n" + "="*60)
    print("✅ GÉNÉRATION TERMINÉE AVEC SUCCÈS")
    print("="*60)
    
    # Rapport final
    print("\n📊 RAPPORT DE GÉNÉRATION :")
    print("-" * 40)
    for repertoire in repertoires:
        fichiers = os.listdir(repertoire)
        print(f"📂 {repertoire}/")
        print(f"   Nombre d'instances : {len(fichiers)}")
        for fichier in fichiers[:3]:  # Affiche les 3 premiers fichiers
            print(f"   • {fichier}")
        if len(fichiers) > 3:
            print(f"   • ... et {len(fichiers) - 3} autres")
        print()
    
    print("📋 UTILISATION DES INSTANCES :")
    print("-" * 40)
    print("""
    01_SAT_Instances/      → Pour l'implémentation du solveur SAT
    02_3SAT_Instances/     → Pour l'implémentation du solveur 3-SAT  
    03_SUBSETSUM_Instances/ → Pour l'implémentation SUBSETSUM
    04_Instances_Difficiles/ → Pour les tests de robustesse
    
    Chaque instance est générée de manière reproductible grâce
    à la graine aléatoire fixe (20241225).
    """)
    
    print("📈 ANALYSE EMPIRIQUE :")
    print("-" * 40)
    print("""
    Pour chaque instance, mesurez :
    1. Temps d'exécution (secondes)
    2. Utilisation mémoire (Mo)
    3. Exactitude du résultat
    
    Utilisez ces mesures pour :
    • Comparer les algorithmes entre eux
    • Analyser la croissance de la complexité
    • Générer des graphiques temps vs. taille
    • Évaluer l'efficacité des optimisations
    """)
    
    print("="*60)
    print("🚀 PRÊT POUR L'ANALYSE EMPIRIQUE")
    print("="*60)

# ==================== POINT D'ENTRÉE ====================
if __name__ == "__main__":
    try:
        generer_instances_completes()
        input("\nAppuyez sur Entrée pour terminer...")
    except KeyboardInterrupt:
        print("\n\n❌ Génération interrompue par l'utilisateur.")
    except Exception as e:
        print(f"\n\n❌ Erreur lors de la génération : {e}")
        print("Veuillez vérifier les permissions d'écriture.")