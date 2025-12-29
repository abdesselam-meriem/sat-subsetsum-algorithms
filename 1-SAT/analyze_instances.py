"""
BENCHMARK SAT - Mesure précise avec peak mémoire
Sortie formatée pour Excel
"""

import os
import sys
import time
import tracemalloc
import re
from typing import List, Tuple, Dict
from pathlib import Path

# ==================================================
# 1. Vérificateur SAT
# ==================================================

def verifier_sat(formule, assignment):
    """
    Vérifie si une affectation satisfait (ou ne contredit pas)
    une formule SAT en CNF.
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

        if not clause_satisfaite and not clause_indeterminee:
            return False

    return True

# ==================================================
# 2. Solveur SAT (backtracking amélioré)
# ==================================================

def solve_sat(formule, assignment, var=1):
    """
    Solveur SAT naïf par backtracking.
    """
    if var == len(assignment):
        return assignment if verifier_sat(formule, assignment) else None

    if assignment[var] is not None:
        return solve_sat(formule, assignment, var + 1)

    for valeur in [True, False]:
        assignment[var] = valeur
        if verifier_sat(formule, assignment):
            resultat = solve_sat(formule, assignment, var + 1)
            if resultat is not None:
                return resultat

    assignment[var] = None
    return None

# ==================================================
# 3. PARSING DES FICHIERS SAT
# ==================================================

def parse_sat_file(filename: str) -> Tuple[List[List[int]], int]:
    """Parse vos fichiers SAT au format texte"""
    clauses = []
    variables = set()
    
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                
                # Ignorer commentaires et lignes vides
                if not line or line.startswith('#'):
                    continue
                
                # Format: (x1 OU ¬x2 OU x3) ou (x1) ou (¬x2 OU x4)
                if '(' in line and ')' in line:
                    # Extraire toutes les clauses de la ligne
                    clause_matches = re.findall(r'\((.*?)\)', line)
                    
                    for clause_content in clause_matches:
                        clause_content = clause_content.strip()
                        
                        if not clause_content:
                            continue
                        
                        # Split par "OU" (insensible à la casse)
                        literals_str = re.split(r'\s+OU\s+', clause_content, flags=re.IGNORECASE)
                        clause = []
                        
                        for lit_str in literals_str:
                            lit_str = lit_str.strip()
                            if not lit_str:
                                continue
                            
                            # Gérer les formats de littéraux
                            negatif = False
                            
                            # Supprimer les espaces avant de vérifier
                            lit_str = lit_str.replace(' ', '')
                            
                            if lit_str.startswith('¬'):
                                # ¬x3
                                negatif = True
                                var_part = lit_str[1:]  # Enlever ¬
                            elif lit_str.startswith('-'):
                                # -x3 ou -3
                                negatif = True
                                var_part = lit_str[1:]  # Enlever -
                            elif lit_str.startswith('~'):
                                # ~x3
                                negatif = True
                                var_part = lit_str[1:]  # Enlever ~
                            else:
                                var_part = lit_str
                            
                            # Extraire le numéro (supprimer 'x' s'il existe)
                            if var_part.startswith('x'):
                                var_num_str = var_part[1:]
                            else:
                                var_num_str = var_part
                            
                            try:
                                var_num = int(var_num_str)
                                if negatif:
                                    clause.append(-var_num)
                                else:
                                    clause.append(var_num)
                                variables.add(var_num)
                            except ValueError:
                                # Si ce n'est pas un nombre, ignorer
                                continue
                        
                        if clause:  # Ajouter seulement les clauses non vides
                            clauses.append(clause)
        
        num_variables = max(variables) if variables else 0
        return clauses, num_variables
        
    except Exception as e:
        print(f"❌ Erreur parsing {filename}: {e}")
        import traceback
        traceback.print_exc()
        return [], 0

# ==================================================
# 4. FONCTIONS DE MESURE ET ANALYSE
# ==================================================

def format_solution(assignment: List) -> str:
    """Formate la solution pour affichage"""
    if assignment is None:
        return "Aucune"
    
    # Filtrer les valeurs None (variables non assignées)
    sol_dict = {}
    for i in range(1, len(assignment)):
        if assignment[i] is not None:
            sol_dict[i] = assignment[i]
    
    if not sol_dict:
        return "Aucune"
    
    sorted_vars = sorted(sol_dict.keys())
    parts = [f"x{var}={'V' if val else 'F'}" for var, val in sol_dict.items()]
    return "[" + ", ".join(parts) + "]"

def verify_solution(clauses: List[List[int]], assignment: List) -> Tuple[bool, str]:
    """Vérifie qu'une solution est correcte"""
    if assignment is None:
        return False, "Pas d'affectation"
    
    # Convertir en dictionnaire
    sol_dict = {}
    for i in range(1, len(assignment)):
        if assignment[i] is not None:
            sol_dict[i] = assignment[i]
    
    if not sol_dict:
        return False, "Affectation vide"
    
    for clause in clauses:
        clause_ok = False
        for lit in clause:
            var = abs(lit)
            if var in sol_dict:
                if (lit > 0 and sol_dict[var]) or (lit < 0 and not sol_dict[var]):
                    clause_ok = True
                    break
        
        if not clause_ok:
            return False, f"Clause {clause} non satisfaite"
    
    return True, "Solution valide"

def measure_sat_instance(filepath: str) -> Dict:
    """Mesure une instance SAT avec peak mémoire"""
    filename = os.path.basename(filepath)
    results = {
        'Fichier': filename,
        'Variables': 0,
        'Clauses': 0,
        'Temps (s)': 0.0,
        'Mémoire (Mo)': 0.0,
        'Résultat': 'ERREUR',
        'Solution': 'Aucune',
        'Vérifié': False,
        'Status': 'ERREUR'
    }
    
    print(f"\n{'='*70}")
    print(f"📊 ANALYSE: {filename}")
    print(f"{'='*70}")
    
    try:
        # 1. Parser le fichier
        clauses, num_vars = parse_sat_file(filepath)
        
        if not clauses:
            print("❌ Aucune clause trouvée")
            return results
        
        results['Variables'] = num_vars
        results['Clauses'] = len(clauses)
        
        print(f"• Variables: {num_vars}")
        print(f"• Clauses: {len(clauses)}")
        print(f"• Exemple clause: {clauses[0] if clauses else 'Aucune'}")
        
        # 2. Préparer pour mesure précise
        import gc
        gc.collect()
        
        # 3. DÉMARRER LE TRACEMALLOC POUR PEAK MÉMOIRE
        tracemalloc.start()
        
        # 4. Mesurer TEMPS
        start_time = time.perf_counter()
        
        # 5. RÉSOUDRE
        assignment = [None] * (num_vars + 1)
        solution = solve_sat(clauses, assignment, 1)
        
        end_time = time.perf_counter()
        
        # 6. OBTENIR LE PEAK MÉMOIRE
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        
        # 7. Calculer métriques
        temps_s = end_time - start_time
        memoire_mo = peak / (1024 * 1024)  # Bytes → Mo
        
        results['Temps (s)'] = temps_s
        results['Mémoire (Mo)'] = memoire_mo
        results['Résultat'] = 'SAT' if solution is not None else 'UNSAT'
        
        if solution is not None:
            # Vérifier la solution
            is_valid, msg = verify_solution(clauses, solution)
            results['Vérifié'] = is_valid
            results['Solution'] = format_solution(solution)
        else:
            results['Solution'] = "Aucune"
        
        results['Status'] = 'OK'
        
        # 8. Afficher résultats
        print(f"\n✅ RÉSULTATS:")
        print(f"   ⏱️  Temps: {temps_s:.6f} secondes")
        print(f"   💾 Mémoire (PEAK): {memoire_mo:.6f} Mo")
        print(f"   🎯 Résultat: {results['Résultat']}")
        if solution is not None:
            print(f"   ✓ Vérifié: {'OUI' if results['Vérifié'] else 'NON'}")
            print(f"   📝 Solution: {results['Solution']}")
        
        # 9. Information sur la complexité
        print(f"\n📈 COMPLEXITÉ:")
        print(f"   • Espace recherche: 2^{num_vars} = {2**num_vars:,} combinaisons")
        print(f"   • Ratio clauses/variables: {len(clauses)/num_vars:.2f}")
        
        return results
        
    except MemoryError:
        print("❌ ERREUR MÉMOIRE: L'instance est trop grande")
        results['Résultat'] = 'MEMORY_ERROR'
        return results
        
    except Exception as e:
        print(f"❌ ERREUR: {e}")
        import traceback
        traceback.print_exc()
        return results

# ==================================================
# 5. ANALYSE DE TOUTES LES INSTANCES
# ==================================================

def analyze_all_instances(directory: str = "01_SAT_Instances"):
    """Analyse toutes les instances dans un dossier"""
    
    if not os.path.exists(directory):
        print(f"❌ Dossier '{directory}' introuvable!")
        print(f"   Chemin actuel: {os.getcwd()}")
        return []
    
    # Chercher fichiers SAT
    files = [f for f in os.listdir(directory) 
             if f.endswith('.txt') and ('SAT' in f or 'sat' in f)]
    files.sort()
    
    if not files:
        print(f"❌ Aucun fichier SAT trouvé dans '{directory}'")
        return []
    
    print(f"\n{'='*80}")
    print(f"🚀 BENCHMARK SAT - {len(files)} INSTANCES")
    print(f"{'='*80}")
    
    all_results = []
    
    for idx, filename in enumerate(files, 1):
        filepath = os.path.join(directory, filename)
        
        print(f"\n[{idx}/{len(files)}] ", end="")
        result = measure_sat_instance(filepath)
        all_results.append(result)
        
        # Résumé rapide
        if result['Status'] == 'OK':
            emoji = "✅" if result['Résultat'] == 'SAT' else "❌"
            print(f"{emoji} {result['Résultat']} - {result['Temps (s)']:.6f}s - {result['Mémoire (Mo)']:.6f}Mo")
    
    return all_results

# ==================================================
# 6. GÉNÉRATION TABLEAU EXCEL
# ==================================================

def generate_excel_table(results: List[Dict]):
    """Génère tableau formaté pour Excel"""
    
    print(f"\n{'='*100}")
    print("📋 TABLEAU EXCEL SAT - PRÊT À COPIER")
    print(f"{'='*100}")
    
    # En-tête avec alignement
    print("\n" + "-" * 120)
    print("| Fichier\t\t| Variables\t| Clauses\t| Temps (s)\t| Mémoire (Mo)\t| Résultat\t| Solution\t|")
    print("-" * 120)
    
    # Données
    for r in results:
        if r['Status'] == 'OK':
            # Format court pour l'affichage
            fichier = r['Fichier'][:25] + "..." if len(r['Fichier']) > 25 else r['Fichier']
            solution = r['Solution'][:20] + "..." if len(r['Solution']) > 20 else r['Solution']
            
            print(f"| {fichier:25} | {r['Variables']:8} | {r['Clauses']:8} | "
                  f"{r['Temps (s)']:10.6f} | {r['Mémoire (Mo)']:10.6f} | "
                  f"{r['Résultat']:8} | {solution:20} |")
        else:
            print(f"| {r['Fichier'][:25]:25} | {'ERREUR':8} | {'ERREUR':8} | "
                  f"{'0.000000':10} | {'0.000000':10} | "
                  f"{'ERREUR':8} | {'ERREUR':20} |")
    
    print("-" * 120)

def generate_simple_table(results: List[Dict]):
    """Génère tableau simplifié pour copier-coller"""
    
    print(f"\n{'='*100}")
    print("📋 VERSION SIMPLIFIÉE (copiez-collez dans Excel)")
    print(f"{'='*100}")
    
    print("\nFichier\tVariables\tClauses\tTemps (s)\tMémoire (Mo)\tRésultat\tSolution")
    for r in results:
        if r['Status'] == 'OK':
            # Solution formatée pour CSV
            solution_csv = r['Solution'].replace('\t', ' ').replace('\n', ' ')
            print(f"{r['Fichier']}\t{r['Variables']}\t{r['Clauses']}\t"
                  f"{r['Temps (s)']:.6f}\t{r['Mémoire (Mo)']:.6f}\t"
                  f"{r['Résultat']}\t{solution_csv}")
        else:
            print(f"{r['Fichier']}\tERROR\tERROR\t0.000000\t0.000000\tERROR\tERROR")

def generate_statistics(results: List[Dict]):
    """Génère des statistiques sur les résultats"""
    
    valides = [r for r in results if r['Status'] == 'OK']
    if not valides:
        print("\n❌ Aucune donnée valide pour les statistiques")
        return
    
    print(f"\n{'='*80}")
    print("📈 STATISTIQUES SAT")
    print(f"{'='*80}")
    
    print(f"\n📊 Données analysées: {len(valides)} instances")
    
    # Temps
    temps_moyen = sum(r['Temps (s)'] for r in valides) / len(valides)
    temps_max = max(r['Temps (s)'] for r in valides)
    temps_min = min(r['Temps (s)'] for r in valides)
    temps_total = sum(r['Temps (s)'] for r in valides)
    
    print(f"\n⏱️  TEMPS D'EXÉCUTION:")
    print(f"   • Total: {temps_total:.6f} secondes")
    print(f"   • Moyen: {temps_moyen:.6f} secondes")
    print(f"   • Max: {temps_max:.6f} secondes ({max(valides, key=lambda x: x['Temps (s)'])['Fichier']})")
    print(f"   • Min: {temps_min:.6f} secondes ({min(valides, key=lambda x: x['Temps (s)'])['Fichier']})")
    
    # Mémoire
    mem_moyenne = sum(r['Mémoire (Mo)'] for r in valides) / len(valides)
    mem_max = max(r['Mémoire (Mo)'] for r in valides)
    mem_min = min(r['Mémoire (Mo)'] for r in valides)
    
    print(f"\n💾 MÉMOIRE (PEAK):")
    print(f"   • Moyenne: {mem_moyenne:.6f} Mo")
    print(f"   • Max: {mem_max:.6f} Mo ({max(valides, key=lambda x: x['Mémoire (Mo)'])['Fichier']})")
    print(f"   • Min: {mem_min:.6f} Mo ({min(valides, key=lambda x: x['Mémoire (Mo)'])['Fichier']})")
    
    # Solutions
    sat_count = sum(1 for r in valides if r['Résultat'] == 'SAT')
    unsat_count = len(valides) - sat_count
    
    print(f"\n✅ SOLUTIONS:")
    print(f"   • SAT: {sat_count} instances ({sat_count/len(valides)*100:.1f}%)")
    print(f"   • UNSAT: {unsat_count} instances ({unsat_count/len(valides)*100:.1f}%)")
    
    # Corrélations
    print(f"\n📈 CORRÉLATIONS:")
    if len(valides) > 1:
        # Temps vs variables
        temps_par_var = [(r['Variables'], r['Temps (s)']) for r in valides]
        temps_par_var.sort()
        
        print(f"   • Temps vs Variables: ", end="")
        if all(temps_par_var[i][1] <= temps_par_var[i+1][1] for i in range(len(temps_par_var)-1)):
            print("Tendance croissante ✓")
        else:
            print("Pas de tendance claire")
        
        # Mémoire vs clauses
        mem_par_clause = [(r['Clauses'], r['Mémoire (Mo)']) for r in valides]
        mem_par_clause.sort()
        
        print(f"   • Mémoire vs Clauses: ", end="")
        if all(mem_par_clause[i][1] <= mem_par_clause[i+1][1] for i in range(len(mem_par_clause)-1)):
            print("Tendance croissante ✓")
        else:
            print("Pas de tendance claire")

# ==================================================
# 7. FONCTION PRINCIPALE
# ==================================================

def main():
    """Fonction principale"""
    print("\n" + "="*80)
    print("🎯 BENCHMARK SAT - Mesure Peak Mémoire")
    print("="*80)
    print("📊 Mesure précise du temps et de la mémoire (peak)")
    print("📋 Génération automatique de tableau Excel")
    print("="*80)
    
    # Configuration
    INSTANCES_DIR = "01_SAT_Instances"
    
    print(f"\n🔍 Recherche d'instances dans: {INSTANCES_DIR}/")
    print(f"📂 Dossier courant: {os.getcwd()}")
    
    # Analyser toutes les instances
    results = analyze_all_instances(INSTANCES_DIR)
    
    if not results:
        print("\n❌ Aucun résultat obtenu.")
        print("   Vérifiez:")
        print(f"   1. Le dossier '{INSTANCES_DIR}' existe")
        print(f"   2. Il contient des fichiers SAT_*.txt")
        print(f"   3. Les fichiers sont au bon format")
        input("\nAppuyez sur Entrée pour quitter...")
        return
    
    # Générer tableaux
    generate_excel_table(results)
    generate_simple_table(results)
    generate_statistics(results)
    
    # Sauvegarde optionnelle
    print(f"\n{'='*80}")
    save = input("💾 Sauvegarder les résultats dans un fichier? (o/n): ").lower()
    
    if save == 'o':
        filename = "resultats_sat_benchmark.csv"
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("Fichier;Variables;Clauses;Temps (s);Mémoire (Mo);Résultat;Solution\n")
            for r in results:
                if r['Status'] == 'OK':
                    solution_csv = r['Solution'].replace(';', ',')
                    f.write(f"{r['Fichier']};{r['Variables']};{r['Clauses']};"
                           f"{r['Temps (s)']:.6f};{r['Mémoire (Mo)']:.6f};"
                           f"{r['Résultat']};{solution_csv}\n")
                else:
                    f.write(f"{r['Fichier']};ERROR;ERROR;0.000000;0.000000;ERROR;ERROR\n")
        
        print(f"✅ Résultats sauvegardés dans: {filename}")
    
    print(f"\n{'='*80}")
    print("🎉 BENCHMARK TERMINÉ !")
    print("="*80)
    print("📋 Copiez-collez le tableau simplifié dans votre fichier Excel.")
    print("📈 Utilisez les statistiques pour votre analyse.")
    
    input("\nAppuyez sur Entrée pour quitter...")

# ==================================================
# 8. TEST RAPIDE AVEC UN FICHIER
# ==================================================

def test_single_file():
    """Test avec un seul fichier"""
    test_file = "01_SAT_Instances/SAT_01_très petite_v5_c10.txt"
    
    if not os.path.exists(test_file):
        print(f"❌ Fichier de test non trouvé: {test_file}")
        return
    
    print(f"\n{'='*60}")
    print(f"🧪 TEST UNITAIRE: {test_file}")
    print(f"{'='*60}")
    
    # Afficher le contenu du fichier
    print("\nContenu du fichier:")
    print("-" * 40)
    with open(test_file, 'r', encoding='utf-8') as f:
        for i, line in enumerate(f, 1):
            print(f"{i:3}: {line.rstrip()}")
    
    # Analyser
    result = measure_sat_instance(test_file)
    
    print(f"\n{'='*60}")
    print("RÉSULTAT DU TEST:")
    for key, value in result.items():
        print(f"{key:15}: {value}")

if __name__ == "__main__":
    # Pour tester un seul fichier (décommentez si nécessaire)
    # test_single_file()
    
    # Pour analyser tout le dossier
    main()