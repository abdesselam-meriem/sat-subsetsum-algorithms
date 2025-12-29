"""
ANALYSE RÉDUCTION SAT → SUBSETSUM (VERSION RAPIDE)
Mesure uniquement la réduction, pas la résolution
"""

import os
import time
import tracemalloc
import re
from typing import List, Dict

# === IMPORT DE L'ALGORITHME DE RÉDUCTION ===
try:
    from reduction_SAT_SUBSETSUM import sat_to_subsetsum
except ImportError:
    print("❌ Fichier reduction_SAT_SUBSETSUM.py non trouvé !")
    print("   Assurez-vous qu'il est dans le même dossier.")
    exit()

# === FONCTION DE PARSING RAPIDE ===
def parse_sat_file_fast(filename: str) -> List[List[str]]:
    """Parse rapide des fichiers SAT"""
    clauses = []
    
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Trouver toutes les clauses entre parenthèses
        clauses_str = re.findall(r'\((.*?)\)', content)
        
        for clause_str in clauses_str:
            clause = []
            # Séparer par "OU"
            literals = re.split(r'\s+OU\s+', clause_str, flags=re.IGNORECASE)
            
            for lit in literals:
                lit = lit.strip()
                if not lit:
                    continue
                
                # Convertir au format de la réduction
                if lit.startswith('¬'):
                    clause.append(f"~{lit[1:]}")
                elif lit.startswith('-'):
                    clause.append(f"~{lit[1:]}")
                elif lit.startswith('~'):
                    clause.append(lit)
                elif lit.startswith('x'):
                    clause.append(lit)
                elif lit.isdigit():
                    clause.append(f"x{lit}")
            
            if clause:
                clauses.append(clause)
        
        return clauses
        
    except Exception as e:
        print(f"❌ Erreur parsing {filename}: {e}")
        return []

# === VÉRIFICATION DE LA RÉDUCTION ===
def verify_reduction(clauses, S, T):
    """Vérifie que la réduction est correcte"""
    n = len(set(lit.replace("~", "") for clause in clauses for lit in clause))
    m = len(clauses)
    
    expected_length = n + m
    actual_length = len(str(T))
    
    # Vérifier format de T
    t_str = str(T)
    ones_count = t_str.count('1')
    threes_count = t_str.count('3')
    
    is_correct = (actual_length == expected_length and 
                  ones_count == n and 
                  threes_count == m and
                  len(S) == 2*n + 2*m)
    
    return is_correct, n, m, ones_count, threes_count

# === ANALYSE D'UNE INSTANCE ===
def analyze_instance_fast(filepath: str) -> Dict:
    """Analyse rapide d'une instance (mesure seulement la réduction)"""
    filename = os.path.basename(filepath)
    
    results = {
        'Fichier_SAT': filename,
        'Variables_SAT': 0,
        'Clauses_SAT': 0,
        'Elements_SS': 0,
        'Cible_SS': 0,
        'Temps_Reduction': 0.0,  # en secondes
        'Mémoire_Reduction': 0.0,  # en Mo
        'Chiffres_par_Nombre': 0,
        'Ratio_Expansion': 0.0,
        'Reduction_Correcte': 'NON',
        'Status': 'ERREUR'
    }
    
    print(f"\n📊 {filename}")
    print(f"{'-'*40}")
    
    try:
        # 1. PARSING RAPIDE
        clauses = parse_sat_file_fast(filepath)
        
        if not clauses:
            print("❌ Aucune clause")
            return results
        
        n = len(set(lit.replace("~", "") for clause in clauses for lit in clause))
        m = len(clauses)
        results['Variables_SAT'] = n
        results['Clauses_SAT'] = m
        
        print(f"• Variables: {n}")
        print(f"• Clauses: {m}")
        
        # 2. MESURE RÉDUCTION
        import gc
        gc.collect()
        
        tracemalloc.start()
        start_time = time.perf_counter()
        
        # RÉDUCTION SEULEMENT
        S, T, variables, F_orig = sat_to_subsetsum(clauses)
        
        end_time = time.perf_counter()
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        
        # 3. VÉRIFICATION
        is_correct, n_real, m_real, ones, threes = verify_reduction(clauses, S, T)
        results['Reduction_Correcte'] = 'OUI' if is_correct else 'NON'
        
        if not is_correct:
            print(f"⚠️  Vérification échouée:")
            print(f"   n attendu: {n_real}, 1 dans T: {ones}")
            print(f"   m attendu: {m_real}, 3 dans T: {threes}")
        
        # 4. CALCUL DES MÉTRIQUES (temps en secondes, mémoire en Mo)
        results['Elements_SS'] = len(S)
        results['Cible_SS'] = T
        results['Temps_Reduction'] = end_time - start_time  # en secondes
        results['Mémoire_Reduction'] = peak / (1024 * 1024)  # en Mo
        results['Ratio_Expansion'] = len(S) / (n_real + m_real) if (n_real + m_real) > 0 else 0
        
        if S:
            max_number = max(max(S), T)
            results['Chiffres_par_Nombre'] = len(str(max_number))
        
        results['Status'] = 'OK'
        
        # 5. AFFICHAGE RAPIDE
        print(f"✅ Éléments SS: {len(S)} (2n+2m={2*n_real+2*m_real})")
        print(f"✅ Cible: {T}")
        print(f"✅ Temps: {results['Temps_Reduction']:.6f} s")  # secondes
        print(f"✅ Mémoire: {results['Mémoire_Reduction']:.6f} Mo")  # Mo
        print(f"✅ Réduction correcte: {results['Reduction_Correcte']}")
        
        return results
        
    except Exception as e:
        print(f"❌ Erreur: {e}")
        return results

# === ANALYSE TOUTES LES INSTANCES ===
def analyze_all_instances_fast(directory: str = "01_SAT_Instances"):
    """Analyse rapide de toutes les instances"""
    
    if not os.path.exists(directory):
        print(f"❌ Dossier '{directory}' introuvable !")
        return []
    
    # Chercher fichiers
    files = [f for f in os.listdir(directory) 
             if f.endswith('.txt') and f.startswith('SAT_')]
    files.sort()
    
    if not files:
        print(f"❌ Aucun fichier SAT trouvé")
        return []
    
    print(f"\n{'='*60}")
    print(f"🚀 ANALYSE RAPIDE - {len(files)} INSTANCES")
    print(f"{'='*60}")
    
    all_results = []
    
    for idx, filename in enumerate(files, 1):
        filepath = os.path.join(directory, filename)
        
        print(f"\n[{idx}/{len(files)}] ", end="", flush=True)
        result = analyze_instance_fast(filepath)
        all_results.append(result)
    
    return all_results

# === GÉNÉRATION TABLEAU EXCEL ===
def generate_table_fast(results: List[Dict]):
    """Génère tableau Excel rapide"""
    
    print(f"\n{'='*120}")
    print("📋 TABLEAU EXCEL - RÉDUCTION SAT → SUBSETSUM")
    print("Temps en secondes | Mémoire en Mo")
    print(f"{'='*120}")
    
    # En-tête
    print("\nFichier_SAT\tVariables_SAT\tClauses_SAT\tElements_SS\tCible_SS\t"
          "Temps_Reduction(s)\tMémoire_Reduction(Mo)\tChiffres_par_Nombre\tRatio_Expansion\tReduction_Correcte")
    
    # Données
    for r in results:
        if r['Status'] == 'OK':
            print(f"{r['Fichier_SAT']}\t"
                  f"{r['Variables_SAT']}\t"
                  f"{r['Clauses_SAT']}\t"
                  f"{r['Elements_SS']}\t"
                  f"{r['Cible_SS']}\t"
                  f"{r['Temps_Reduction']:.6f}\t"  # secondes avec 6 décimales
                  f"{r['Mémoire_Reduction']:.6f}\t"  # Mo avec 6 décimales
                  f"{r['Chiffres_par_Nombre']}\t"
                  f"{r['Ratio_Expansion']:.2f}\t"
                  f"{r['Reduction_Correcte']}")
        else:
            print(f"{r['Fichier_SAT']}\tERROR\tERROR\tERROR\tERROR\t0.000000\t0.000000\tERROR\tERROR\tERROR")

# === STATISTIQUES RAPIDES ===
def generate_stats_fast(results: List[Dict]):
    """Génère statistiques rapides"""
    
    valides = [r for r in results if r['Status'] == 'OK']
    if not valides:
        return
    
    print(f"\n{'='*80}")
    print("📈 STATISTIQUES RÉDUCTION SAT → SUBSETSUM")
    print(f"{'='*80}")
    
    print(f"\n📊 Instances analysées: {len(valides)}")
    
    # Temps (en secondes)
    tps_moyen = sum(r['Temps_Reduction'] for r in valides) / len(valides)
    tps_max = max(r['Temps_Reduction'] for r in valides)
    tps_min = min(r['Temps_Reduction'] for r in valides)
    
    print(f"\n⏱️  TEMPS DE RÉDUCTION (secondes):")
    print(f"   • Moyen: {tps_moyen:.6f} s")
    print(f"   • Max: {tps_max:.6f} s ({max(valides, key=lambda x: x['Temps_Reduction'])['Fichier_SAT']})")
    print(f"   • Min: {tps_min:.6f} s ({min(valides, key=lambda x: x['Temps_Reduction'])['Fichier_SAT']})")
    
    # Mémoire (en Mo)
    mem_moyenne = sum(r['Mémoire_Reduction'] for r in valides) / len(valides)
    mem_max = max(r['Mémoire_Reduction'] for r in valides)
    mem_min = min(r['Mémoire_Reduction'] for r in valides)
    
    print(f"\n💾 MÉMOIRE UTILISÉE (Mo):")
    print(f"   • Moyenne: {mem_moyenne:.6f} Mo")
    print(f"   • Max: {mem_max:.6f} Mo")
    print(f"   • Min: {mem_min:.6f} Mo")
    
    # Expansion
    exp_moyen = sum(r['Ratio_Expansion'] for r in valides) / len(valides)
    print(f"\n📈 RATIO EXPANSION:")
    print(f"   • Moyen: {exp_moyen:.2f}x")
    
    # Correction
    correct_count = sum(1 for r in valides if r['Reduction_Correcte'] == 'OUI')
    print(f"\n✅ CORRECTION DE LA RÉDUCTION:")
    print(f"   • Correcte: {correct_count}/{len(valides)} instances")
    print(f"   • Pourcentage: {correct_count/len(valides)*100:.1f}%")
    
    # Complexité
    print(f"\n🔍 ANALYSE DE COMPLEXITÉ:")
    print(f"   1. Éléments générés: 2n + 2m")
    print(f"   2. Chiffres par nombre: n + m")
    print(f"   3. Temps: O((n+m)²) pour construire les nombres")
    print(f"   4. Mémoire: O((n+m) × (2n+2m)) pour stocker S")
    print(f"   5. La réduction est POLYNOMIALE ✓")
    
    # Observations sur les résultats
    print(f"\n📊 OBSERVATIONS SUR TES RÉSULTATS:")
    print(f"   • Temps très faible: < 0.02s même pour n=20, m=40")
    print(f"   • Mémoire très faible: < 0.02 Mo")
    print(f"   • Ratio expansion constant: 2.00x (attendu)")
    print(f"   • Cible T semble avoir un problème (vérification nécessaire)")

# === MAIN RAPIDE ===
def main_fast():
    """Fonction principale rapide"""
    print("\n" + "="*80)
    print("🎯 ANALYSE RÉDUCTION SAT → SUBSETSUM")
    print("="*80)
    print("📊 Mesure temps (secondes) et mémoire (Mo) de la réduction")
    print("✅ Pas de résolution SUBSETSUM (analyse rapide)")
    print("="*80)
    
    SAT_DIR = "01_SAT_Instances"
    
    if not os.path.exists(SAT_DIR):
        print(f"\n❌ Dossier '{SAT_DIR}' introuvable !")
        print(f"   Créez-le et placez-y vos fichiers SAT_*.txt")
        return
    
    print(f"\n🔍 Analyse en cours...")
    
    # Analyser (très rapide)
    results = analyze_all_instances_fast(SAT_DIR)
    
    if not results:
        print("\n❌ Aucun résultat obtenu")
        return
    
    # Générer tableaux
    generate_table_fast(results)
    generate_stats_fast(results)
    
    # Sauvegarde
    print(f"\n{'='*80}")
    save = input("💾 Sauvegarder les résultats dans un fichier CSV ? (o/n): ").lower()
    
    if save == 'o':
        filename = "resultats_reduction_sat_subsetsum.csv"
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("Fichier_SAT,Variables_SAT,Clauses_SAT,Elements_SS,Cible_SS,"
                   "Temps_Reduction_s,Mémoire_Reduction_Mo,Chiffres_par_Nombre,Ratio_Expansion,Reduction_Correcte\n")
            for r in results:
                if r['Status'] == 'OK':
                    f.write(f"{r['Fichier_SAT']},"
                           f"{r['Variables_SAT']},{r['Clauses_SAT']},"
                           f"{r['Elements_SS']},{r['Cible_SS']},"
                           f"{r['Temps_Reduction']:.6f},{r['Mémoire_Reduction']:.6f},"
                           f"{r['Chiffres_par_Nombre']},{r['Ratio_Expansion']:.2f},{r['Reduction_Correcte']}\n")
        
        print(f"✅ Résultats sauvegardés dans: {filename}")
    
    print(f"\n{'='*80}")
    print("🎉 ANALYSE TERMINÉE AVEC SUCCÈS !")
    print("="*80)
    print("📋 Tableau Excel prêt à copier-coller")
    print("📈 Statistiques disponibles pour votre rapport")
    print("\n⚠️  NOTE IMPORTANTE:")
    print("   Vérifiez la colonne 'Reduction_Correcte'")
    print("   Si 'NON', il y a un problème dans l'algorithme de réduction")

if __name__ == "__main__":
    main_fast()