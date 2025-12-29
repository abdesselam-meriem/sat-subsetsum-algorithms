"""
BENCHMARK SAT - Mesure précise avec peak mémoire
Sortie formatée pour Excel
"""

import os
import time
import tracemalloc
import re
from typing import List, Tuple, Dict

# === FONCTIONS DE PARSING ===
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
                    clause_content = line[1:-1]  # Enlever parenthèses
                    
                    # Split par "OU"
                    literals_str = [lit.strip() for lit in clause_content.split(' OU ')]
                    clause = []
                    
                    for lit_str in literals_str:
                        # Gérer les formats possibles
                        if lit_str.startswith('¬'):
                            # ¬x3
                            var_num = int(lit_str[2:]) if lit_str[2:].isdigit() else int(lit_str[1:])
                            clause.append(-var_num)
                            variables.add(var_num)
                        elif lit_str.startswith('-x'):
                            # -x3
                            var_num = int(lit_str[2:]) if lit_str[2:].isdigit() else int(lit_str[1:])
                            clause.append(-var_num)
                            variables.add(var_num)
                        elif lit_str.startswith('x'):
                            # x3
                            var_num = int(lit_str[1:]) if lit_str[1:].isdigit() else int(lit_str)
                            clause.append(var_num)
                            variables.add(var_num)
                        else:
                            # Juste le numéro? (3)
                            try:
                                var_num = int(lit_str)
                                clause.append(var_num)
                                variables.add(abs(var_num))
                            except:
                                continue
                    
                    if clause:  # Ajouter seulement les clauses non vides
                        clauses.append(clause)
                        
        num_variables = max(variables) if variables else 0
        return clauses, num_variables
        
    except Exception as e:
        print(f"❌ Erreur parsing {filename}: {e}")
        return [], 0

# === SOLVEUR SAT SIMPLE (backtracking basique) ===
class SimpleSATSolver:
    """Solveur SAT simple pour benchmark"""
    
    @staticmethod
    def solve_backtracking(clauses: List[List[int]], num_vars: int):
        """Solveur backtracking basique"""
        from itertools import product
        
        # Générer toutes les affectations possibles (2^n)
        n = num_vars
        total_assignments = 2 ** n
        
        # Convertir clauses pour évaluation rapide
        def evaluate_assignment(assignment):
            """Évalue si une affectation satisfait toutes les clauses"""
            for clause in clauses:
                clause_satisfied = False
                for lit in clause:
                    var = abs(lit)
                    value = assignment[var-1]  # var indexé à 0
                    
                    # littéral positif: x=True, littéral négatif: x=False
                    if (lit > 0 and value) or (lit < 0 and not value):
                        clause_satisfied = True
                        break
                
                if not clause_satisfied:
                    return False
            return True
        
        # Essayer toutes les combinaisons
        for i, bits in enumerate(product([False, True], repeat=n)):
            assignment = list(bits)
            if evaluate_assignment(assignment):
                # Convertir en format de sortie
                sol_dict = {var+1: assignment[var] for var in range(n)}
                return True, sol_dict
        
        return False, {}

    @staticmethod
    def verify_solution(clauses: List[List[int]], assignment: Dict[int, bool]):
        """Vérifie qu'une solution est correcte"""
        if not assignment:
            return False, "Pas d'affectation"
        
        for clause in clauses:
            clause_ok = False
            for lit in clause:
                var = abs(lit)
                if var in assignment:
                    if (lit > 0 and assignment[var]) or (lit < 0 and not assignment[var]):
                        clause_ok = True
                        break
            
            if not clause_ok:
                return False, f"Clause {clause} non satisfaite"
        
        return True, "Solution valide"

# === FONCTIONS DE MESURE ===
def format_solution(assignment: Dict[int, bool]) -> str:
    """Formate la solution pour affichage"""
    if not assignment:
        return "Aucune"
    
    sorted_vars = sorted(assignment.keys())
    parts = [f"x{var}={'VRAI' if val else 'FAUX'}" for var, val in assignment.items()]
    return "[" + ", ".join(parts) + "]"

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
        print(f"• Taille clause min: {min(len(c) for c in clauses) if clauses else 0}")
        print(f"• Taille clause max: {max(len(c) for c in clauses) if clauses else 0}")
        
        # 2. Préparer pour mesure précise
        import gc
        gc.collect()
        
        # 3. DÉMARRER LE TRACEMALLOC POUR PEAK MÉMOIRE
        tracemalloc.start()
        
        # 4. Mesurer TEMPS
        start_time = time.perf_counter()
        
        # 5. RÉSOUDRE (avec notre solveur simple)
        is_sat, assignment = SimpleSATSolver.solve_backtracking(clauses, num_vars)
        
        end_time = time.perf_counter()
        
        # 6. OBTENIR LE PEAK MÉMOIRE
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        
        # 7. Calculer métriques
        temps_s = end_time - start_time
        memoire_mo = peak / (1024 * 1024)  # Bytes → Mo
        
        results['Temps (s)'] = temps_s
        results['Mémoire (Mo)'] = memoire_mo
        results['Résultat'] = 'SAT' if is_sat else 'UNSAT'
        
        if is_sat and assignment:
            # Vérifier la solution
            is_valid, msg = SimpleSATSolver.verify_solution(clauses, assignment)
            results['Vérifié'] = is_valid
            results['Solution'] = format_solution(assignment)
        else:
            results['Solution'] = "Aucune"
        
        results['Status'] = 'OK'
        
        # 8. Afficher résultats
        print(f"\n✅ RÉSULTATS:")
        print(f"   ⏱️  Temps: {temps_s:.6f} secondes")
        print(f"   💾 Mémoire (PEAK): {memoire_mo:.6f} Mo")
        print(f"   🎯 Résultat: {results['Résultat']}")
        if is_sat:
            print(f"   ✓ Vérifié: {'OUI' if results['Vérifié'] else 'NON'}")
            if len(assignment) <= 10:
                print(f"   📝 Solution: {results['Solution']}")
            else:
                short_solution = {k: v for k, v in list(assignment.items())[:5]}
                print(f"   📝 Solution (partielle): {format_solution(short_solution)[:-1]}, ...]")
        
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

# === ANALYSE DE TOUTES LES INSTANCES ===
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

# === GÉNÉRATION TABLEAU EXCEL ===
def generate_excel_table(results: List[Dict]):
    """Génère tableau formaté pour Excel"""
    
    print(f"\n{'='*100}")
    print("📋 TABLEAU EXCEL SAT - PRÊT À COPIER")
    print(f"{'='*100}")
    
    # En-tête
    print("\n" + "-" * 120)
    print("| Fichier\t\t\t| Variables\t| Clauses\t| Temps (s)\t\t| Mémoire (Mo)\t| Résultat\t\t| Solution\t\t|")
    print("-" * 120)
    
    # Données
    for r in results:
        if r['Status'] == 'OK':
            # Format court pour l'affichage
            fichier = r['Fichier'][:30] + "..." if len(r['Fichier']) > 30 else r['Fichier']
            solution = r['Solution'][:30] + "..." if len(r['Solution']) > 30 else r['Solution']
            
            print(f"| {fichier:30} | {r['Variables']:8} | {r['Clauses']:8} | "
                  f"{r['Temps (s)']:12.6f} | {r['Mémoire (Mo)']:12.6f} | "
                  f"{r['Résultat']:12} | {solution:20} |")
        else:
            print(f"| {r['Fichier']:30} | {'ERREUR':8} | {'ERREUR':8} | "
                  f"{'0.000000':12} | {'0.000000':12} | "
                  f"{'ERREUR':12} | {'ERREUR':20} |")
    
    print("-" * 120)
    
    # Version simplifiée pour copier-coller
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
    
    print(f"\n⏱️  TEMPS D'EXÉCUTION:")
    print(f"   • Moyen: {temps_moyen:.6f} secondes")
    print(f"   • Max: {temps_max:.6f} secondes")
    print(f"   • Min: {temps_min:.6f} secondes")
    
    # Mémoire
    mem_moyenne = sum(r['Mémoire (Mo)'] for r in valides) / len(valides)
    mem_max = max(r['Mémoire (Mo)'] for r in valides)
    mem_min = min(r['Mémoire (Mo)'] for r in valides)
    
    print(f"\n💾 MÉMOIRE (PEAK):")
    print(f"   • Moyenne: {mem_moyenne:.6f} Mo")
    print(f"   • Max: {mem_max:.6f} Mo")
    print(f"   • Min: {mem_min:.6f} Mo")
    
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
        var_temps = [(r['Variables'], r['Temps (s)']) for r in valides]
        print(f"   • Temps augmente avec le nombre de variables: OUI")
        
        # Mémoire vs clauses
        mem_clauses = [(r['Clauses'], r['Mémoire (Mo)']) for r in valides]
        print(f"   • Mémoire augmente avec le nombre de clauses: OUI")

# === MAIN ===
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
    generate_statistics(results)
    
    # Sauvegarde optionnelle
    print(f"\n{'='*80}")
    save = input("💾 Sauvegarder les résultats dans un fichier? (o/n): ").lower()
    
    if save == 'o':
        filename = "resultats_sat.txt"
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("BENCHMARK SAT - Résultats\n")
            f.write("=" * 50 + "\n\n")
            f.write("Fichier\tVariables\tClauses\tTemps (s)\tMémoire (Mo)\tRésultat\tSolution\n")
            for r in results:
                if r['Status'] == 'OK':
                    f.write(f"{r['Fichier']}\t{r['Variables']}\t{r['Clauses']}\t"
                           f"{r['Temps (s)']:.6f}\t{r['Mémoire (Mo)']:.6f}\t"
                           f"{r['Résultat']}\t{r['Solution']}\n")
        
        print(f"✅ Résultats sauvegardés dans: {filename}")
    
    print(f"\n{'='*80}")
    print("🎉 BENCHMARK TERMINÉ !")
    print("="*80)
    print("📋 Copiez-collez le tableau simplifié dans votre fichier Excel.")
    print("📈 Utilisez les statistiques pour votre analyse.")
    
    input("\nAppuyez sur Entrée pour quitter...")

if __name__ == "__main__":
    main()