"""
GÉNÉRATEUR DE TABLEAU EXCEL POUR SUBSETSUM
Mesure précise avec peak mémoire - Version simplifiée
"""

import os
import time
import tracemalloc
from SUBSETSUM_DYNQ import subset_sum_dp
from Solveur_SUBSETSUM import subset_sum_backtracking

def lire_instance(chemin_fichier):
    """Lit un fichier instance SUBSETSUM"""
    with open(chemin_fichier, 'r', encoding='utf-8') as f:
        lignes = [l.strip() for l in f if l.strip()]
    
    cible = None
    nombres = []
    
    for ligne in lignes:
        if ligne.startswith('# Cible :'):
            cible = int(ligne.split(':')[1].strip())
        elif ligne and ligne[0].isdigit():
            nombres.append(int(ligne))
    
    return nombres, cible

def mesurer_peak_memoire(algorithme, S, T):
    """Mesure PIC mémoire (le plus fiable)"""
    tracemalloc.start()
    
    debut = time.perf_counter()
    resultat = algorithme(S, T)
    fin = time.perf_counter()
    
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    
    temps = fin - debut
    memoire = peak / 1024 / 1024  # Convertir en MB
    
    return resultat, temps, memoire

def analyser_toutes_instances():
    """Analyse toutes les instances et génère tableau"""
    dossier = "03_SUBSETSUM_Instances"
    
    if not os.path.exists(dossier):
        print(f"❌ Dossier '{dossier}' introuvable!")
        return []
    
    fichiers = sorted([f for f in os.listdir(dossier) if f.endswith('.txt')])
    
    print("=" * 100)
    print("📊 GÉNÉRATION DU TABLEAU EXCEL - SUBSETSUM")
    print("=" * 100)
    print(f"📁 Dossier: {dossier}")
    print(f"📄 {len(fichiers)} fichiers à analyser")
    print("⏳ Mesure en cours (peak mémoire)...")
    print()
    
    resultats = []
    
    for idx, fichier in enumerate(fichiers, 1):
        chemin = os.path.join(dossier, fichier)
        
        print(f"[{idx}/{len(fichiers)}] {fichier}")
        
        try:
            # Lire instance
            S, T = lire_instance(chemin)
            
            # Mesurer Backtracking
            result_bt, temps_bt, mem_bt = mesurer_peak_memoire(
                subset_sum_backtracking, S, T
            )
            
            # Mesurer Programmation Dynamique
            result_dp, temps_dp, mem_dp = mesurer_peak_memoire(
                subset_sum_dp, S, T
            )
            
            # Vérifier cohérence
            solution_valide = (result_bt is not None) == (result_dp is not None)
            
            # Stocker résultats
            resultats.append({
                'fichier': fichier,
                'elements': len(S),
                'cible': T,
                'temps_bt': temps_bt,
                'temps_dp': temps_dp,
                'mem_bt': mem_bt,
                'mem_dp': mem_dp,
                'resultat': 'SOLUTION' if result_bt else 'PAS DE SOLUTION',
                'solution': result_bt if result_bt else 'Aucun',
                'coherent': solution_valide
            })
            
            print(f"   ✅ BT: {temps_bt:.6f}s, {mem_bt:.4f}MB | "
                  f"DP: {temps_dp:.6f}s, {mem_dp:.4f}MB")
            
        except Exception as e:
            print(f"   ❌ Erreur: {e}")
            resultats.append({
                'fichier': fichier,
                'elements': 'ERREUR',
                'cible': 'ERREUR',
                'temps_bt': 0,
                'temps_dp': 0,
                'mem_bt': 0,
                'mem_dp': 0,
                'resultat': 'ERREUR',
                'solution': f"Erreur: {e}",
                'coherent': False
            })
    
    return resultats

def generer_tableau_excel(resultats):
    """Génère un tableau formaté pour Excel"""
    print("\n" + "=" * 120)
    print("📋 TABLEAU EXCEL PRÊT À COPIER")
    print("=" * 120)
    
    # En-tête
    print("\n" + "-" * 120)
    print("| Fichier\t\t| Éléments\t| Cible\t| Temps_BT (s)\t| Temps_DP (s)\t| Mem_BT (MB)\t| Mem_DP (MB)\t| Résultat\t\t| Sous-ensemble |")
    print("-" * 120)
    
    # Données
    for r in resultats:
        if r['elements'] == 'ERREUR':
            print(f"| {r['fichier']}\t| {r['elements']}\t| {r['cible']}\t| "
                  f"{r['temps_bt']:.6f}\t| {r['temps_dp']:.6f}\t| "
                  f"{r['mem_bt']:.4f}\t| {r['mem_dp']:.4f}\t| "
                  f"{r['resultat']}\t\t| {r['solution']} |")
        else:
            print(f"| {r['fichier']}\t| {r['elements']}\t\t| {r['cible']}\t\t| "
                  f"{r['temps_bt']:.6f}\t| {r['temps_dp']:.6f}\t| "
                  f"{r['mem_bt']:.4f}\t| {r['mem_dp']:.4f}\t| "
                  f"{r['resultat']}\t| {r['solution']} |")
    
    print("-" * 120)
    
    # Version simplifiée pour copier-coller direct
    print("\n" + "=" * 120)
    print("📋 VERSION SIMPLIFIÉE (copiez-collez dans Excel)")
    print("=" * 120)
    
    print("\nFichier\tÉléments\tCible\tTemps_BT (s)\tTemps_DP (s)\tMem_BT (MB)\tMem_DP (MB)\tRésultat\tSous-ensemble")
    for r in resultats:
        print(f"{r['fichier']}\t{r['elements']}\t{r['cible']}\t"
              f"{r['temps_bt']:.6f}\t{r['temps_dp']:.6f}\t"
              f"{r['mem_bt']:.6f}\t{r['mem_dp']:.6f}\t"
              f"{r['resultat']}\t{r['solution']}")

def generer_statistiques(resultats):
    """Génère des statistiques"""
    print("\n" + "=" * 100)
    print("📈 STATISTIQUES")
    print("=" * 100)
    
    # Filtrer les résultats valides
    valides = [r for r in resultats if r['elements'] != 'ERREUR']
    
    if not valides:
        print("Aucune donnée valide à analyser.")
        return
    
    print(f"\n📊 {len(valides)} instances valides analysées")
    
    # Temps moyens
    temps_bt_moyen = sum(r['temps_bt'] for r in valides) / len(valides)
    temps_dp_moyen = sum(r['temps_dp'] for r in valides) / len(valides)
    
    print(f"\n⏱️  Temps moyens:")
    print(f"   • Backtracking: {temps_bt_moyen:.6f} secondes")
    print(f"   • Programmation Dynamique: {temps_dp_moyen:.6f} secondes")
    print(f"   • Ratio DP/BT: {temps_dp_moyen/temps_bt_moyen:.2f}x")
    
    # Mémoire moyenne
    mem_bt_moyen = sum(r['mem_bt'] for r in valides) / len(valides)
    mem_dp_moyen = sum(r['mem_dp'] for r in valides) / len(valides)
    
    print(f"\n💾 Mémoire moyenne (pic):")
    print(f"   • Backtracking: {mem_bt_moyen:.6f} MB")
    print(f"   • Programmation Dynamique: {mem_dp_moyen:.6f} MB")
    print(f"   • Ratio DP/BT: {mem_dp_moyen/mem_bt_moyen:.2f}x")
    
    # Solutions
    solutions = sum(1 for r in valides if r['resultat'] == 'SOLUTION')
    print(f"\n✅ Solutions trouvées: {solutions}/{len(valides)}")
    
    # Cohérence
    coherents = sum(1 for r in valides if r['coherent'])
    print(f"🔍 Algorithmes cohérents: {coherents}/{len(valides)}")

def main():
    """Fonction principale"""
    print("🔬 GÉNÉRATEUR DE DONNÉES EXCEL - SUBSETSUM")
    print("   Utilise la méthode 'peak mémoire' pour des mesures précises")
    print("   =========================================")
    
    # Vérifier que les algorithmes existent
    try:
        from SUBSETSUM_DYNQ import subset_sum_dp
        from Solveur_SUBSETSUM import subset_sum_backtracking
        print("✅ Algorithmes chargés avec succès")
    except ImportError as e:
        print(f"❌ Erreur: {e}")
        print("Assurez-vous que SUBSETSUM_DYNQ.py et Solveur_SUBSETSUM.py sont dans le même dossier.")
        input("\nAppuyez sur Entrée pour quitter...")
        return
    
    # Analyser toutes les instances
    resultats = analyser_toutes_instances()
    
    if not resultats:
        print("❌ Aucun résultat généré.")
        input("\nAppuyez sur Entrée pour quitter...")
        return
    
    # Générer tableau Excel
    generer_tableau_excel(resultats)
    
    # Générer statistiques
    generer_statistiques(resultats)
    
    # Option pour sauvegarder dans un fichier
    print("\n" + "=" * 100)
    sauvegarder = input("💾 Voulez-vous sauvegarder les résultats dans un fichier texte? (o/n): ").lower()
    
    if sauvegarder == 'o':
        nom_fichier = "resultats_subsetsum.txt"
        with open(nom_fichier, 'w', encoding='utf-8') as f:
            f.write("RÉSULTATS SUBSETSUM - Peak Mémoire\n")
            f.write("=" * 50 + "\n\n")
            
            f.write("Fichier\tÉléments\tCible\tTemps_BT (s)\tTemps_DP (s)\tMem_BT (MB)\tMem_DP (MB)\tRésultat\tSous-ensemble\n")
            for r in resultats:
                f.write(f"{r['fichier']}\t{r['elements']}\t{r['cible']}\t"
                       f"{r['temps_bt']:.6f}\t{r['temps_dp']:.6f}\t"
                       f"{r['mem_bt']:.6f}\t{r['mem_dp']:.6f}\t"
                       f"{r['resultat']}\t{r['solution']}\n")
        
        print(f"✅ Résultats sauvegardés dans: {nom_fichier}")
    
    print("\n" + "=" * 100)
    print("🎉 ANALYSE TERMINÉE !")
    print("Copiez-collez le tableau ci-dessus dans votre fichier Excel.")
    print("=" * 100)
    
    input("\nAppuyez sur Entrée pour quitter...")

if __name__ == "__main__":
    main()