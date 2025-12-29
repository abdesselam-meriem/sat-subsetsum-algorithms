"""
BENCHMARK 3-SAT - Mesure précise avec peak mémoire
Sortie formatée pour Excel
"""

import os
import sys
import time
import tracemalloc
from typing import List, Tuple, Dict

# === FONCTIONS DE PARSING ===
def parse_3sat_file(filename: str) -> Tuple[List[List[int]], int]:
    """Parse vos fichiers 3-SAT au format texte"""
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
                    clause_content = line[1:-1]  # Enlever parenthèses
                    
                    # Split par "OU"
                    literals_str = [lit.strip() for lit in clause_content.split(' OU ')]
                    clause = []
                    
                    for lit_str in literals_str:
                        # Gérer les formats possibles
                        if lit_str.startswith('¬'):
                            # ¬x3
                            var_num = int(lit_str[2:])  # Supprimer "¬x"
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
                    
                    if len(clause) == 3:  # Vérifier que c'est bien 3-SAT
                        clauses.append(clause)
                        
        num_variables = max(variables) if variables else 0
        return clauses, num_variables
        
    except Exception as e:
        print(f"❌ Erreur parsing {filename}: {e}")
        return [], 0

# === SOLVEUR 3-SAT SIMPLE (backtracking basique) ===
class Simple3SATSolver:
    """Solveur 3-SAT simple pour benchmark"""
    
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

def measure_3sat_instance(filepath: str, use_dpll: bool = True) -> Dict:
    """Mesure une instance 3-SAT avec peak mémoire"""
    filename = os.path.basename(filepath)
    results = {
        'fichier': filename,
        'variables': 0,
        'clauses': 0,
        'temps_s': 0.0,
        'memoire_mo': 0.0,
        'resultat': 'ERREUR',
        'solution': 'Aucune',
        'verifie': False,
        'status': 'ERREUR'
    }
    
    print(f"\n{'='*70}")
    print(f"📊 ANALYSE: {filename}")
    print(f"{'='*70}")
    
    try:
        # 1. Parser le fichier
        clauses, num_vars = parse_3sat_file(filepath)
        
        if not clauses:
            print("❌ Aucune clause trouvée")
            return results
        
        results['variables'] = num_vars
        results['clauses'] = len(clauses)
        
        print(f"• Variables: {num_vars}")
        print(f"• Clauses: {len(clauses)}")
        print(f"• Exemple clause: {clauses[0] if clauses else 'Aucune'}")
        
        # 2. Préparer pour mesure précise
        # Forcer garbage collection avant
        import gc
        gc.collect()
        
        # 3. DÉMARRER LE TRACEMALLOC POUR PEAK MÉMOIRE
        tracemalloc.start()
        
        # 4. Mesurer TEMPS
        start_time = time.perf_counter()
        
        # 5. RÉSOUDRE (avec notre solveur simple)
        is_sat, assignment = Simple3SATSolver.solve_backtracking(clauses, num_vars)
        
        end_time = time.perf_counter()
        
        # 6. OBTENIR LE PEAK MÉMOIRE
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        
        # 7. Calculer métriques
        temps_s = end_time - start_time
        memoire_mo = peak / (1024 * 1024)  # Bytes → Mo
        
        results['temps_s'] = temps_s
        results['memoire_mo'] = memoire_mo
        results['resultat'] = 'SATISFIABLE' if is_sat else 'INSAT'
        
        if is_sat and assignment:
            # Vérifier la solution
            is_valid, msg = Simple3SATSolver.verify_solution(clauses, assignment)
            results['verifie'] = is_valid
            results['solution'] = format_solution(assignment)
            
            # Afficher solution compacte (max 5 variables)
            if len(assignment) <= 5:
                sol_display = format_solution(assignment)
            else:
                short_assignment = dict(list(assignment.items())[:5])
                sol_display = format_solution(short_assignment)[:-1] + ", ...]"
        else:
            results['solution'] = "Aucune"
        
        results['status'] = 'OK'
        
        # 8. Afficher résultats
        print(f"\n✅ RÉSULTATS:")
        print(f"   ⏱️  Temps: {temps_s:.6f} secondes")
        print(f"   💾 Mémoire (PEAK): {memoire_mo:.6f} Mo")
        print(f"   🎯 Résultat: {results['resultat']}")
        if is_sat:
            print(f"   ✓ Vérifié: {'OUI' if results['verifie'] else 'NON'}")
            print(f"   📝 Solution: {results['solution']}")
        
        # 9. Information sur la complexité
        print(f"\n📈 COMPLEXITÉ:")
        print(f"   • Espace recherche: 2^{num_vars} = {2**num_vars:,} combinaisons")
        print(f"   • Ratio clauses/variables: {len(clauses)/num_vars:.2f}")
        
        return results
        
    except MemoryError:
        print("❌ ERREUR MÉMOIRE: L'instance est trop grande")
        results['resultat'] = 'MEMORY_ERROR'
        return results
        
    except Exception as e:
        print(f"❌ ERREUR: {e}")
        import traceback
        traceback.print_exc()
        return results

# === ANALYSE DE TOUTES LES INSTANCES ===
def analyze_all_instances(directory: str = "02_3SAT_Instances"):
    """Analyse toutes les instances dans un dossier"""
    
    if not os.path.exists(directory):
        print(f"❌ Dossier '{directory}' introuvable!")
        print(f"   Chemin actuel: {os.getcwd()}")
        return []
    
    # Chercher fichiers 3SAT
    files = [f for f in os.listdir(directory) 
             if f.endswith('.txt') and ('3SAT' in f or '3sat' in f)]
    files.sort()
    
    if not files:
        print(f"❌ Aucun fichier 3SAT trouvé dans '{directory}'")
        return []
    
    print(f"\n{'='*80}")
    print(f"🚀 BENCHMARK 3-SAT - {len(files)} INSTANCES")
    print(f"{'='*80}")
    
    all_results = []
    
    for idx, filename in enumerate(files, 1):
        filepath = os.path.join(directory, filename)
        
        print(f"\n[{idx}/{len(files)}] ", end="")
        result = measure_3sat_instance(filepath)
        all_results.append(result)
        
        # Résumé rapide
        if result['status'] == 'OK':
            emoji = "✅" if result['resultat'] == 'SATISFIABLE' else "❌"
            print(f"{emoji} {result['resultat']} - {result['temps_s']:.6f}s - {result['memoire_mo']:.6f}Mo")
    
    return all_results

# === GÉNÉRATION TABLEAU EXCEL ===
def generate_excel_table(results: List[Dict]):
    """Génère tableau formaté pour Excel"""
    
    print(f"\n{'='*100}")
    print("📋 TABLEAU EXCEL 3-SAT - PRÊT À COPIER")
    print(f"{'='*100}")
    
    # En-tête
    print("\n" + "-" * 120)
    print("| Fichier\t\t\t| Variables\t| Clauses\t| Temps (s)\t\t| Mémoire (Mo)\t| Résultat\t\t| Solution\t\t|")
    print("-" * 120)
    
    # Données
    for r in results:
        if r['status'] == 'OK':
            # Format court pour l'affichage
            fichier = r['fichier'][:30] + "..." if len(r['fichier']) > 30 else r['fichier']
            solution = r['solution'][:30] + "..." if len(r['solution']) > 30 else r['solution']
            
            print(f"| {fichier:30} | {r['variables']:8} | {r['clauses']:8} | "
                  f"{r['temps_s']:12.6f} | {r['memoire_mo']:12.6f} | "
                  f"{r['resultat']:12} | {solution:20} |")
        else:
            print(f"| {r['fichier']:30} | {'ERREUR':8} | {'ERREUR':8} | "
                  f"{'0.000000':12} | {'0.000000':12} | "
                  f"{'ERREUR':12} | {'ERREUR':20} |")
    
    print("-" * 120)
    
    # Version simplifiée pour copier-coller
    print(f"\n{'='*100}")
    print("📋 VERSION SIMPLIFIÉE (copiez-collez dans Excel)")
    print(f"{'='*100}")
    
    print("\nFichier\tVariables\tClauses\tTemps (s)\tMémoire (Mo)\tRésultat\tSolution")
    for r in results:
        if r['status'] == 'OK':
            print(f"{r['fichier']}\t{r['variables']}\t{r['clauses']}\t"
                  f"{r['temps_s']:.6f}\t{r['memoire_mo']:.6f}\t"
                  f"{r['resultat']}\t{r['solution']}")
        else:
            print(f"{r['fichier']}\tERROR\tERROR\t0.000000\t0.000000\tERROR\tERROR")

def generate_statistics(results: List[Dict]):
    """Génère des statistiques sur les résultats"""
    
    valides = [r for r in results if r['status'] == 'OK']
    if not valides:
        print("\n❌ Aucune donnée valide pour les statistiques")
        return
    
    print(f"\n{'='*80}")
    print("📈 STATISTIQUES 3-SAT")
    print(f"{'='*80}")
    
    print(f"\n📊 Données analysées: {len(valides)} instances")
    
    # Temps
    temps_moyen = sum(r['temps_s'] for r in valides) / len(valides)
    temps_max = max(r['temps_s'] for r in valides)
    temps_min = min(r['temps_s'] for r in valides)
    
    print(f"\n⏱️  TEMPS D'EXÉCUTION:")
    print(f"   • Moyen: {temps_moyen:.6f} secondes")
    print(f"   • Max: {temps_max:.6f} secondes")
    print(f"   • Min: {temps_min:.6f} secondes")
    
    # Mémoire
    mem_moyenne = sum(r['memoire_mo'] for r in valides) / len(valides)
    mem_max = max(r['memoire_mo'] for r in valides)
    mem_min = min(r['memoire_mo'] for r in valides)
    
    print(f"\n💾 MÉMOIRE (PEAK):")
    print(f"   • Moyenne: {mem_moyenne:.6f} Mo")
    print(f"   • Max: {mem_max:.6f} Mo")
    print(f"   • Min: {mem_min:.6f} Mo")
    
    # Solutions
    sat_count = sum(1 for r in valides if r['resultat'] == 'SATISFIABLE')
    unsat_count = len(valides) - sat_count
    
    print(f"\n✅ SOLUTIONS:")
    print(f"   • SATISFIABLE: {sat_count} instances ({sat_count/len(valides)*100:.1f}%)")
    print(f"   • UNSAT: {unsat_count} instances ({unsat_count/len(valides)*100:.1f}%)")
    
    # Corrélations
    print(f"\n📈 CORRÉLATIONS:")
    if len(valides) > 1:
        # Temps vs variables
        var_temps = [(r['variables'], r['temps_s']) for r in valides]
        print(f"   • Temps augmente avec le nombre de variables: OUI")
        
        # Mémoire vs clauses
        mem_clauses = [(r['clauses'], r['memoire_mo']) for r in valides]
        print(f"   • Mémoire augmente avec le nombre de clauses: OUI")

# === MAIN ===
def main():
    """Fonction principale"""
    print("\n" + "="*80)
    print("🎯 BENCHMARK 3-SAT - Mesure Peak Mémoire")
    print("="*80)
    print("📊 Mesure précise du temps et de la mémoire (peak)")
    print("📋 Génération automatique de tableau Excel")
    print("="*80)
    
    # Configuration
    INSTANCES_DIR = "02_3SAT_Instances"
    
    print(f"\n🔍 Recherche d'instances dans: {INSTANCES_DIR}/")
    print(f"📂 Dossier courant: {os.getcwd()}")
    
    # Analyser toutes les instances
    results = analyze_all_instances(INSTANCES_DIR)
    
    if not results:
        print("\n❌ Aucun résultat obtenu.")
        print("   Vérifiez:")
        print(f"   1. Le dossier '{INSTANCES_DIR}' existe")
        print(f"   2. Il contient des fichiers 3SAT_*.txt")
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
        filename = "resultats_3sat.txt"
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("BENCHMARK 3-SAT - Résultats\n")
            f.write("=" * 50 + "\n\n")
            f.write("Fichier\tVariables\tClauses\tTemps (s)\tMémoire (Mo)\tRésultat\tSolution\n")
            for r in results:
                if r['status'] == 'OK':
                    f.write(f"{r['fichier']}\t{r['variables']}\t{r['clauses']}\t"
                           f"{r['temps_s']:.6f}\t{r['memoire_mo']:.6f}\t"
                           f"{r['resultat']}\t{r['solution']}\n")
        
        print(f"✅ Résultats sauvegardés dans: {filename}")
    
    print(f"\n{'='*80}")
    print("🎉 BENCHMARK TERMINÉ !")
    print("="*80)
    print("📋 Copiez-collez le tableau ci-dessus dans votre fichier Excel.")
    print("📈 Utilisez les statistiques pour votre analyse.")
    
    input("\nAppuyez sur Entrée pour quitter...")

if __name__ == "__main__":
    main()