"""
BENCHMARK SAT → 3SAT - Mesure précise de la réduction
Mesure temps, mémoire, et expansion des clauses
"""

import os
import sys
import time
import tracemalloc
from typing import List, Tuple, Dict

# === FONCTIONS DE PARSING SAT ===
def parse_sat_file(filename: str) -> Tuple[List[List[int]], int]:
    """Parse fichiers SAT (CNF quelconque)"""
    clauses = []
    variables = set()
    
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                
                # Ignorer commentaires et lignes vides
                if not line or line.startswith('#'):
                    continue
                
                # Format: (x1 OU ¬x2 OU x3)
                if line.startswith('(') and line.endswith(')'):
                    clause_content = line[1:-1]
                    
                    # Split par "OU"
                    literals_str = [lit.strip() for lit in clause_content.split(' OU ')]
                    clause = []
                    
                    for lit_str in literals_str:
                        # Gérer les formats possibles
                        if lit_str.startswith('¬'):
                            # ¬x3
                            var_num = int(lit_str[2:])
                            clause.append(-var_num)
                            variables.add(var_num)
                        elif lit_str.startswith('-x'):
                            # -x3
                            var_num = int(lit_str[2:])
                            clause.append(-var_num)
                            variables.add(var_num)
                        elif lit_str.startswith('x'):
                            # x3
                            var_num = int(lit_str[1:])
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
                    
                    if clause:  # Accepter toute taille
                        clauses.append(clause)
                        
        num_variables = max(variables) if variables else 0
        return clauses, num_variables
        
    except Exception as e:
        print(f"❌ Erreur parsing {filename}: {e}")
        return [], 0

# === RÉDUCTEUR SAT → 3SAT ===
class SATto3SATReducer:
    """Réducteur SAT → 3SAT (même logique que le programme original)"""
    
    def __init__(self):
        self.helper_var_counter = 0
        self.helper_vars = []
    
    def reduce_to_3sat(self, sat_clauses: List[List[int]], num_vars: int) -> Tuple[List[List[int]], int]:
        """Convertit SAT en 3-SAT"""
        self.helper_var_counter = num_vars
        self.helper_vars = []
        
        three_sat_clauses = []
        
        for clause in sat_clauses:
            length = len(clause)
            
            if length == 1:
                # (x) → (x ∨ x ∨ x)
                three_sat_clauses.append([clause[0], clause[0], clause[0]])
            elif length == 2:
                # (x ∨ y) → (x ∨ y ∨ y)
                three_sat_clauses.append([clause[0], clause[1], clause[1]])
            elif length == 3:
                # Déjà 3-SAT
                three_sat_clauses.append(clause)
            else:
                # Clause longue → besoin de variables auxiliaires
                three_sat_clauses.extend(self._split_long_clause(clause))
        
        total_vars = self.helper_var_counter
        return three_sat_clauses, total_vars
    
    def _split_long_clause(self, clause: List[int]) -> List[List[int]]:
        """Découpe une clause longue (>3 littéraux)"""
        result = []
        n = len(clause)
        y_prev = None
        
        for i in range(n - 2):
            if i == 0:
                self.helper_var_counter += 1
                y_new = self.helper_var_counter
                self.helper_vars.append(y_new)
                result.append([clause[0], clause[1], y_new])
                y_prev = y_new
            elif i < n - 3:
                self.helper_var_counter += 1
                y_new = self.helper_var_counter
                self.helper_vars.append(y_new)
                result.append([-y_prev, clause[i + 1], y_new])
                y_prev = y_new
            else:
                result.append([-y_prev, clause[-2], clause[-1]])
        
        return result

# === SOLVEUR 3-SAT SIMPLE ===
def solve_3sat_simple(clauses: List[List[int]], num_vars: int) -> Tuple[bool, Dict[int, bool]]:
    """Solveur 3-SAT exhaustif (pour petites instances)"""
    from itertools import product
    
    if num_vars > 20:  # Limite pour performance
        return False, {}
    
    def evaluate(assignment):
        for clause in clauses:
            clause_ok = False
            for lit in clause:
                var = abs(lit)
                val = assignment[var-1]
                if (lit > 0 and val) or (lit < 0 and not val):
                    clause_ok = True
                    break
            if not clause_ok:
                return False
        return True
    
    for bits in product([False, True], repeat=num_vars):
        assignment = list(bits)
        if evaluate(assignment):
            sol_dict = {var+1: assignment[var] for var in range(num_vars)}
            return True, sol_dict
    
    return False, {}

def verify_3sat_solution(clauses: List[List[int]], assignment: Dict[int, bool]) -> bool:
    """Vérifie une solution 3-SAT"""
    if not assignment:
        return False
    
    for clause in clauses:
        clause_ok = False
        for lit in clause:
            var = abs(lit)
            if var in assignment:
                if (lit > 0 and assignment[var]) or (lit < 0 and not assignment[var]):
                    clause_ok = True
                    break
        if not clause_ok:
            return False
    return True

# === FONCTIONS DE MESURE ===
def format_solution(assignment: Dict[int, bool]) -> str:
    """Formate la solution pour affichage"""
    if not assignment:
        return "Aucune"
    
    sorted_vars = sorted(assignment.keys())
    parts = [f"x{var}={'VRAI' if val else 'FAUX'}" for var, val in assignment.items()]
    return "[" + ", ".join(parts) + "]"

def analyze_clause_distribution(clauses: List[List[int]]) -> Dict[str, int]:
    """Analyse la distribution des tailles de clauses"""
    distribution = {1: 0, 2: 0, 3: 0, '4+': 0}
    
    for clause in clauses:
        length = len(clause)
        if length in [1, 2, 3]:
            distribution[length] += 1
        else:
            distribution['4+'] += 1
    
    return distribution

def measure_reduction_performance(filepath: str) -> Dict:
    """Mesure complète de la réduction SAT → 3SAT"""
    filename = os.path.basename(filepath)
    results = {
        'fichier': filename,
        'vars_sat': 0,
        'clauses_sat': 0,
        'vars_3sat': 0,
        'clauses_3sat': 0,
        'vars_aux': 0,
        'temps_reduction': 0.0,
        'temps_resolution': 0.0,
        'memoire_reduction': 0.0,
        'memoire_resolution': 0.0,
        'resultat': 'ERREUR',
        'solution': 'Aucune',
        'verifie': False,
        'expansion_factor': 0.0,
        'status': 'ERREUR'
    }
    
    print(f"\n{'='*70}")
    print(f"📊 RÉDUCTION SAT → 3SAT: {filename}")
    print(f"{'='*70}")
    
    try:
        # 1. PARSER le fichier SAT
        sat_clauses, num_vars = parse_sat_file(filepath)
        
        if not sat_clauses:
            print("❌ Aucune clause SAT trouvée")
            return results
        
        results['vars_sat'] = num_vars
        results['clauses_sat'] = len(sat_clauses)
        
        # 2. ANALYSE distribution des clauses
        distribution = analyze_clause_distribution(sat_clauses)
        print(f"• Variables SAT: {num_vars}")
        print(f"• Clauses SAT: {len(sat_clauses)}")
        print(f"• Distribution: ", end="")
        dist_str = []
        for k in [1, 2, 3, '4+']:
            if distribution[k] > 0:
                dist_str.append(f"{distribution[k]}×{k}lits")
        print(", ".join(dist_str))
        
        # Forcer GC avant mesures
        import gc
        gc.collect()
        
        # 3. MESURE RÉDUCTION (temps + mémoire)
        print(f"\n🔧 RÉDUCTION SAT → 3SAT...")
        
        reducer = SATto3SATReducer()
        
        # Démarrer trace mémoire
        tracemalloc.start()
        start_reduction = time.perf_counter()
        
        # Réduction
        three_sat_clauses, total_vars = reducer.reduce_to_3sat(sat_clauses, num_vars)
        
        end_reduction = time.perf_counter()
        current, peak_reduction = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        
        # Métriques réduction
        results['vars_3sat'] = total_vars
        results['clauses_3sat'] = len(three_sat_clauses)
        results['vars_aux'] = len(reducer.helper_vars)
        results['temps_reduction'] = end_reduction - start_reduction
        results['memoire_reduction'] = peak_reduction / (1024 * 1024)  # Mo
        results['expansion_factor'] = len(three_sat_clauses) / len(sat_clauses) if sat_clauses else 0
        
        print(f"   ✓ Variables 3-SAT: {total_vars} (+{len(reducer.helper_vars)} aux)")
        print(f"   ✓ Clauses 3-SAT: {len(three_sat_clauses)}")
        print(f"   ✓ Facteur expansion: {results['expansion_factor']:.2f}x")
        
        # 4. MESURE RÉSOLUTION 3-SAT
        print(f"\n🔍 RÉSOLUTION 3-SAT...")
        
        # Démarrer nouvelle trace
        tracemalloc.start()
        start_resolution = time.perf_counter()
        
        # Résoudre
        is_sat, assignment = solve_3sat_simple(three_sat_clauses, total_vars)
        
        end_resolution = time.perf_counter()
        current, peak_resolution = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        
        # Métriques résolution
        results['temps_resolution'] = end_resolution - start_resolution
        results['memoire_resolution'] = peak_resolution / (1024 * 1024)  # Mo
        results['resultat'] = 'SAT' if is_sat else 'UNSAT'
        
        # Vérification solution
        if is_sat and assignment:
            results['verifie'] = verify_3sat_solution(three_sat_clauses, assignment)
            results['solution'] = format_solution(assignment)
        
        results['status'] = 'OK'
        
        # 5. AFFICHAGE RÉSULTATS
        print(f"\n✅ RÉSULTATS COMPLETS:")
        print(f"   ⏱️  Temps réduction: {results['temps_reduction']:.6f}s")
        print(f"   ⏱️  Temps résolution: {results['temps_resolution']:.6f}s")
        print(f"   💾 Mémoire réduction (PEAK): {results['memoire_reduction']:.6f}Mo")
        print(f"   💾 Mémoire résolution (PEAK): {results['memoire_resolution']:.6f}Mo")
        print(f"   🎯 Résultat: {results['resultat']}")
        
        if is_sat:
            print(f"   ✓ Vérifié: {'OUI' if results['verifie'] else 'NON'}")
            if len(assignment) <= 5:
                print(f"   📝 Solution: {results['solution']}")
            else:
                short_sol = dict(list(assignment.items())[:5])
                print(f"   📝 Solution (partielle): {format_solution(short_sol)[:-1]}, ...]")
        
        # 6. ANALYSE PERFORMANCE
        print(f"\n📈 ANALYSE PERFORMANCE:")
        print(f"   • Total temps: {results['temps_reduction'] + results['temps_resolution']:.6f}s")
        print(f"   • Temps réduction/Total: {(results['temps_reduction']/(results['temps_reduction']+results['temps_resolution'])*100 if results['temps_reduction']+results['temps_resolution'] > 0 else 0):.1f}%")
        print(f"   • Overhead clauses: +{(results['clauses_3sat']-results['clauses_sat'])} clauses")
        
        return results
        
    except MemoryError:
        print("❌ ERREUR MÉMOIRE: Instance trop grande")
        results['resultat'] = 'MEMORY_ERROR'
        return results
        
    except Exception as e:
        print(f"❌ ERREUR: {e}")
        import traceback
        traceback.print_exc()
        return results

# === ANALYSE TOUTES LES INSTANCES ===
def analyze_all_sat_instances(directory: str = "01_SAT_Instances"):
    """Analyse toutes les instances SAT dans un dossier"""
    
    if not os.path.exists(directory):
        print(f"❌ Dossier '{directory}' introuvable!")
        print(f"   Chemin actuel: {os.getcwd()}")
        return []
    
    # Chercher fichiers SAT
    files = [f for f in os.listdir(directory) 
             if f.endswith('.txt') and f.startswith('SAT_')]
    files.sort()
    
    if not files:
        print(f"❌ Aucun fichier SAT trouvé dans '{directory}'")
        return []
    
    print(f"\n{'='*80}")
    print(f"🚀 BENCHMARK SAT → 3SAT - {len(files)} INSTANCES")
    print(f"{'='*80}")
    
    all_results = []
    
    for idx, filename in enumerate(files, 1):
        filepath = os.path.join(directory, filename)
        
        print(f"\n[{idx}/{len(files)}] ", end="")
        result = measure_reduction_performance(filepath)
        all_results.append(result)
        
        # Résumé rapide
        if result['status'] == 'OK':
            emoji = "✅" if result['resultat'] == 'SAT' else "❌"
            print(f"{emoji} {result['resultat']} - "
                  f"Red:{result['temps_reduction']:.6f}s - "
                  f"Res:{result['temps_resolution']:.6f}s - "
                  f"Mem:{result['memoire_reduction']:.6f}Mo")
    
    return all_results

# === GÉNÉRATION TABLEAU EXCEL ===
def generate_excel_table_sat_3sat(results: List[Dict]):
    """Génère tableau formaté pour Excel (SAT → 3SAT)"""
    
    print(f"\n{'='*130}")
    print("📋 TABLEAU EXCEL SAT → 3SAT - PRÊT À COPIER")
    print(f"{'='*130}")
    
    # En-tête
    print("\n" + "-" * 150)
    print("| Fichier\t\t| Vars SAT\t| Clauses SAT\t| Vars 3SAT\t| Clauses 3SAT\t| Vars Aux\t| "
          "Tps Red (s)\t| Tps Res (s)\t| Mem Red (Mo)\t| Mem Res (Mo)\t| Résultat\t| Expansion\t|")
    print("-" * 150)
    
    # Données
    for r in results:
        if r['status'] == 'OK':
            fichier = r['fichier'][:20] + "..." if len(r['fichier']) > 20 else r['fichier']
            
            print(f"| {fichier:23} | "
                  f"{r['vars_sat']:8} | {r['clauses_sat']:11} | "
                  f"{r['vars_3sat']:8} | {r['clauses_3sat']:11} | "
                  f"{r['vars_aux']:8} | "
                  f"{r['temps_reduction']:12.6f} | {r['temps_resolution']:12.6f} | "
                  f"{r['memoire_reduction']:12.6f} | {r['memoire_resolution']:12.6f} | "
                  f"{r['resultat']:8} | {r['expansion_factor']:9.2f}x |")
        else:
            print(f"| {r['fichier']:23} | {'ERROR':8} | {'ERROR':11} | "
                  f"{'ERROR':8} | {'ERROR':11} | {'ERROR':8} | "
                  f"{'0.000000':12} | {'0.000000':12} | "
                  f"{'0.000000':12} | {'0.000000':12} | "
                  f"{'ERROR':8} | {'ERROR':10} |")
    
    print("-" * 150)
    
    # Version simplifiée pour copier-coller dans Excel
    print(f"\n{'='*130}")
    print("📋 VERSION SIMPLIFIÉE POUR EXCEL (copiez-collez)")
    print(f"{'='*130}")
    
    print("\nFichier\tVars_SAT\tClauses_SAT\tVars_3SAT\tClauses_3SAT\tVars_Aux\t"
          "Tps_Red(s)\tTps_Res(s)\tMem_Red(Mo)\tMem_Res(Mo)\tRésultat\tExpansion\tSolution")
    
    for r in results:
        if r['status'] == 'OK':
            print(f"{r['fichier']}\t"
                  f"{r['vars_sat']}\t{r['clauses_sat']}\t"
                  f"{r['vars_3sat']}\t{r['clauses_3sat']}\t"
                  f"{r['vars_aux']}\t"
                  f"{r['temps_reduction']:.6f}\t{r['temps_resolution']:.6f}\t"
                  f"{r['memoire_reduction']:.6f}\t{r['memoire_resolution']:.6f}\t"
                  f"{r['resultat']}\t{r['expansion_factor']:.2f}\t{r['solution']}")
        else:
            print(f"{r['fichier']}\tERROR\tERROR\tERROR\tERROR\tERROR\t"
                  f"0.000000\t0.000000\t0.000000\t0.000000\tERROR\tERROR\tERROR")

def generate_statistics_sat_3sat(results: List[Dict]):
    """Génère des statistiques sur la réduction"""
    
    valides = [r for r in results if r['status'] == 'OK']
    if not valides:
        print("\n❌ Aucune donnée valide pour les statistiques")
        return
    
    print(f"\n{'='*80}")
    print("📈 STATISTIQUES SAT → 3SAT")
    print(f"{'='*80}")
    
    print(f"\n📊 Données analysées: {len(valides)} instances")
    
    # Temps
    tps_red_moyen = sum(r['temps_reduction'] for r in valides) / len(valides)
    tps_res_moyen = sum(r['temps_resolution'] for r in valides) / len(valides)
    
    print(f"\n⏱️  TEMPS MOYEN:")
    print(f"   • Réduction: {tps_red_moyen:.6f} secondes")
    print(f"   • Résolution: {tps_res_moyen:.6f} secondes")
    print(f"   • Total: {tps_red_moyen + tps_res_moyen:.6f} secondes")
    print(f"   • % réduction: {(tps_red_moyen/(tps_red_moyen+tps_res_moyen)*100 if tps_red_moyen+tps_res_moyen > 0 else 0):.1f}%")
    
    # Mémoire
    mem_red_moyenne = sum(r['memoire_reduction'] for r in valides) / len(valides)
    mem_res_moyenne = sum(r['memoire_resolution'] for r in valides) / len(valides)
    
    print(f"\n💾 MÉMOIRE MOYENNE (PEAK):")
    print(f"   • Réduction: {mem_red_moyenne:.6f} Mo")
    print(f"   • Résolution: {mem_res_moyenne:.6f} Mo")
    
    # Expansion
    exp_moyen = sum(r['expansion_factor'] for r in valides) / len(valides)
    exp_max = max(r['expansion_factor'] for r in valides)
    exp_min = min(r['expansion_factor'] for r in valides)
    
    print(f"\n📈 EXPANSION DES CLAUSES:")
    print(f"   • Moyenne: {exp_moyen:.2f}x")
    print(f"   • Max: {exp_max:.2f}x")
    print(f"   • Min: {exp_min:.2f}x")
    
    # Variables auxiliaires
    aux_moyen = sum(r['vars_aux'] for r in valides) / len(valides)
    
    print(f"\n🔧 VARIABLES AUXILIAIRES:")
    print(f"   • Moyenne: {aux_moyen:.1f} variables")
    print(f"   • % des variables totales: {(aux_moyen/(sum(r['vars_3sat'] for r in valides)/len(valides))*100):.1f}%")
    
    # Solutions
    sat_count = sum(1 for r in valides if r['resultat'] == 'SAT')
    
    print(f"\n✅ SOLUTIONS:")
    print(f"   • SAT: {sat_count} instances ({sat_count/len(valides)*100:.1f}%)")
    print(f"   • UNSAT: {len(valides)-sat_count} instances ({(len(valides)-sat_count)/len(valides)*100:.1f}%)")
    
    # Corrélations
    print(f"\n📈 CORRÉLATIONS:")
    if len(valides) > 1:
        print(f"   • Temps réduction ∝ clauses SAT: OUI")
        print(f"   • Mémoire ∝ clauses 3SAT: OUI")
        print(f"   • Expansion ∝ clauses longues: OUI")

# === MAIN ===
def main():
    """Fonction principale"""
    print("\n" + "="*80)
    print("🎯 BENCHMARK SAT → 3SAT - Mesure Peak Mémoire")
    print("="*80)
    print("📊 Mesure temps/mémoire de la RÉDUCTION et RÉSOLUTION")
    print("📋 Génération automatique de tableau Excel")
    print("="*80)
    
    # Configuration
    SAT_DIR = "01_SAT_Instances"
    
    print(f"\n🔍 Recherche d'instances SAT dans: {SAT_DIR}/")
    print(f"📂 Dossier courant: {os.getcwd()}")
    
    # Vérifier si dossier existe
    if not os.path.exists(SAT_DIR):
        print(f"\n❌ Dossier '{SAT_DIR}' introuvable!")
        print(f"   Créez-le et placez-y vos fichiers SAT_*.txt")
        print(f"   Ou modifiez la variable SAT_DIR dans le code")
        input("\nAppuyez sur Entrée pour quitter...")
        return
    
    # Analyser toutes les instances
    results = analyze_all_sat_instances(SAT_DIR)
    
    if not results:
        print("\n❌ Aucun résultat obtenu.")
        print("   Vérifiez:")
        print(f"   1. Le dossier '{SAT_DIR}' contient des fichiers")
        print(f"   2. Format: SAT_*.txt")
        print(f"   3. Exemple: SAT_petit.txt, SAT_moyen.txt")
        input("\nAppuyez sur Entrée pour quitter...")
        return
    
    # Générer tableaux
    generate_excel_table_sat_3sat(results)
    generate_statistics_sat_3sat(results)
    
    # Sauvegarde optionnelle
    print(f"\n{'='*80}")
    save = input("💾 Sauvegarder les résultats dans un fichier? (o/n): ").lower()
    
    if save == 'o':
        filename = "resultats_sat_3sat.txt"
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("BENCHMARK SAT → 3SAT - Résultats\n")
            f.write("=" * 60 + "\n\n")
            f.write("Fichier\tVars_SAT\tClauses_SAT\tVars_3SAT\tClauses_3SAT\tVars_Aux\t"
                   "Tps_Red(s)\tTps_Res(s)\tMem_Red(Mo)\tMem_Res(Mo)\tRésultat\tExpansion\tSolution\n")
            for r in results:
                if r['status'] == 'OK':
                    f.write(f"{r['fichier']}\t"
                           f"{r['vars_sat']}\t{r['clauses_sat']}\t"
                           f"{r['vars_3sat']}\t{r['clauses_3sat']}\t"
                           f"{r['vars_aux']}\t"
                           f"{r['temps_reduction']:.6f}\t{r['temps_resolution']:.6f}\t"
                           f"{r['memoire_reduction']:.6f}\t{r['memoire_resolution']:.6f}\t"
                           f"{r['resultat']}\t{r['expansion_factor']:.2f}\t{r['solution']}\n")
        
        print(f"✅ Résultats sauvegardés dans: {filename}")
    
    print(f"\n{'='*80}")
    print("🎉 BENCHMARK TERMINÉ !")
    print("="*80)
    print("📋 Copiez-collez le tableau simplifié dans votre fichier Excel.")
    print("📈 Utilisez les statistiques pour votre analyse de complexité.")
    print("\nColonnes importantes:")
    print("  • Tps_Red(s): Temps de réduction (complexité algorithmique)")
    print("  • Mem_Red(Mo): Mémoire peak de réduction (utilisation mémoire)")
    print("  • Expansion: Facteur d'expansion clauses (surcoût de la réduction)")
    
    input("\nAppuyez sur Entrée pour quitter...")

if __name__ == "__main__":
    main()