import matplotlib.pyplot as plt

# Vos données SAT
donnees_sat = {
    'variables': [5, 8, 10, 12, 15, 20],
    'clauses': [10, 16, 20, 24, 30, 40],
    'temps': [0.000129, 0.00038, 0.000907, 0.000167, 0.00458, 0.000575],
    'memoire': [0.000496, 0.00061, 0.000671, 0.000504, 0.00103, 0.00061],
    'resultat': ['SAT', 'UNSAT', 'UNSAT', 'UNSAT', 'UNSAT', 'UNSAT']
}

def graphique_temps_sat():
    """Graphique 1: Temps d'exécution SAT"""
    plt.figure(figsize=(12, 7))
    
    plt.plot(donnees_sat['variables'], donnees_sat['temps'], 'b-o', 
             label='SAT Backtracking', linewidth=2, markersize=10, markerfacecolor='white')
    
    plt.xlabel('Nombre de variables (n)', fontsize=13, fontweight='bold')
    plt.ylabel('Temps d\'exécution (secondes)', fontsize=13, fontweight='bold')
    plt.title('SAT - Temps d\'exécution en fonction du nombre de variables', 
              fontsize=15, fontweight='bold', pad=20)
    
    plt.legend(fontsize=12, loc='upper left')
    plt.grid(True, alpha=0.3, linestyle='--')
    
    # Ajouter les valeurs sur les points
    for i, (x, y) in enumerate(zip(donnees_sat['variables'], donnees_sat['temps'])):
        plt.annotate(f'{y:.6f}', (x, y), textcoords="offset points", 
                    xytext=(0,10), ha='center', fontsize=9, color='blue')
    
    plt.tight_layout()
    plt.savefig('Graphique_Temps_SAT.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("✅ Graphique 1 sauvegardé: Graphique_Temps_SAT.png")

def graphique_memoire_sat():
    """Graphique 2: Utilisation mémoire SAT"""
    plt.figure(figsize=(12, 7))
    
    plt.plot(donnees_sat['variables'], donnees_sat['memoire'], 'g-^', 
             label='SAT (Mémoire)', linewidth=2, markersize=10, markerfacecolor='white')
    
    plt.xlabel('Nombre de variables (n)', fontsize=13, fontweight='bold')
    plt.ylabel('Mémoire utilisée (Mo)', fontsize=13, fontweight='bold')
    plt.title('SAT - Utilisation mémoire en fonction du nombre de variables', 
              fontsize=15, fontweight='bold', pad=20)
    
    plt.legend(fontsize=12, loc='upper left')
    plt.grid(True, alpha=0.3, linestyle='--')
    
    # Ajouter les valeurs sur les points
    for i, (x, y) in enumerate(zip(donnees_sat['variables'], donnees_sat['memoire'])):
        plt.annotate(f'{y:.6f} Mo', (x, y), textcoords="offset points", 
                    xytext=(0,10), ha='center', fontsize=9, color='green')
    
    plt.tight_layout()
    plt.savefig('Graphique_Memoire_SAT.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("✅ Graphique 2 sauvegardé: Graphique_Memoire_SAT.png")

def graphique_temps_clauses():
    """Graphique 3: Temps vs Nombre de clauses"""
    plt.figure(figsize=(12, 7))
    
    plt.scatter(donnees_sat['clauses'], donnees_sat['temps'], 
                s=100, c='red', alpha=0.7, edgecolors='black')
    
    # Ajouter une ligne de tendance
    import numpy as np
    if len(donnees_sat['clauses']) > 1:
        z = np.polyfit(donnees_sat['clauses'], donnees_sat['temps'], 1)
        p = np.poly1d(z)
        plt.plot(donnees_sat['clauses'], p(donnees_sat['clauses']), 
                "r--", alpha=0.5, label=f'Tendance: y={z[0]:.2e}x+{z[1]:.2e}')
    
    plt.xlabel('Nombre de clauses (m)', fontsize=13, fontweight='bold')
    plt.ylabel('Temps d\'exécution (secondes)', fontsize=13, fontweight='bold')
    plt.title('SAT - Temps en fonction du nombre de clauses', 
              fontsize=15, fontweight='bold', pad=20)
    
    plt.legend(fontsize=11)
    plt.grid(True, alpha=0.3, linestyle='--')
    
    # Ajouter étiquettes pour chaque point
    for i, (x, y) in enumerate(zip(donnees_sat['clauses'], donnees_sat['temps'])):
        plt.annotate(f'n={donnees_sat["variables"][i]}', (x, y), 
                    textcoords="offset points", xytext=(5,5), 
                    ha='left', fontsize=9)
    
    plt.tight_layout()
    plt.savefig('Graphique_Temps_vs_Clauses_SAT.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("✅ Graphique 3 sauvegardé: Graphique_Temps_vs_Clauses_SAT.png")

def graphique_comparaison_sat():
    """Graphique 4: Comparaison côte à côte"""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
    
    # Sous-graphique 1: Temps
    ax1.plot(donnees_sat['variables'], donnees_sat['temps'], 'b-o', 
             label='Temps', linewidth=2, markersize=8)
    ax1.set_xlabel('Nombre de variables (n)', fontsize=11, fontweight='bold')
    ax1.set_ylabel('Temps (secondes)', fontsize=11, fontweight='bold')
    ax1.set_title('Temps d\'exécution', fontsize=13, fontweight='bold')
    ax1.legend(fontsize=10)
    ax1.grid(True, alpha=0.3)
    
    # Sous-graphique 2: Mémoire
    ax2.plot(donnees_sat['variables'], donnees_sat['memoire'], 'g-^', 
             label='Mémoire', linewidth=2, markersize=8)
    ax2.set_xlabel('Nombre de variables (n)', fontsize=11, fontweight='bold')
    ax2.set_ylabel('Mémoire (Mo)', fontsize=11, fontweight='bold')
    ax2.set_title('Utilisation mémoire', fontsize=13, fontweight='bold')
    ax2.legend(fontsize=10)
    ax2.grid(True, alpha=0.3)
    
    plt.suptitle('SAT - Analyse des performances', 
                 fontsize=15, fontweight='bold', y=1.02)
    plt.tight_layout()
    plt.savefig('Graphique_Comparaison_SAT.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("✅ Graphique 4 sauvegardé: Graphique_Comparaison_SAT.png")

def graphique_croissance_exponentielle():
    """Graphique 5: Croissance exponentielle théorique vs pratique"""
    plt.figure(figsize=(12, 7))
    
    # Courbe théorique (2^n)
    import numpy as np
    n_values = range(min(donnees_sat['variables']), max(donnees_sat['variables']) + 1)
    theorique = [2**n for n in n_values]
    
    # Normaliser pour comparer avec le temps
    max_temps = max(donnees_sat['temps'])
    max_theorique = max(theorique)
    theorique_normalise = [t/max_theorique * max_temps for t in theorique]
    
    # Courbe pratique (vos données)
    plt.plot(donnees_sat['variables'], donnees_sat['temps'], 'b-o', 
             label='Pratique (mesuré)', linewidth=2, markersize=10, markerfacecolor='white')
    
    # Courbe théorique
    plt.plot(n_values, theorique_normalise, 'r--', 
             label='Théorique (O(2^n))', linewidth=2, alpha=0.7)
    
    plt.xlabel('Nombre de variables (n)', fontsize=13, fontweight='bold')
    plt.ylabel('Temps d\'exécution (normalisé)', fontsize=13, fontweight='bold')
    plt.title('SAT - Croissance exponentielle: Pratique vs Théorique', 
              fontsize=15, fontweight='bold', pad=20)
    
    plt.legend(fontsize=12, loc='upper left')
    plt.grid(True, alpha=0.3, linestyle='--')
    plt.yscale('log')  # Échelle log pour voir l'exponentielle
    
    plt.tight_layout()
    plt.savefig('Graphique_Croissance_SAT.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("✅ Graphique 5 sauvegardé: Graphique_Croissance_SAT.png")

def generer_analyse_sat():
    """Génère une analyse statistique des résultats SAT"""
    print("\n" + "="*60)
    print("📈 ANALYSE STATISTIQUE DES RÉSULTATS SAT")
    print("="*60)
    
    if not donnees_sat['variables']:
        print("❌ Aucune donnée disponible.")
        return
    
    print(f"\n📊 Données analysées: {len(donnees_sat['variables'])} instances")
    print(f"   Variables: {min(donnees_sat['variables'])} à {max(donnees_sat['variables'])}")
    print(f"   Clauses: {min(donnees_sat['clauses'])} à {max(donnees_sat['clauses'])}")
    
    # Temps
    print(f"\n⏱️  TEMPS D'EXÉCUTION:")
    print(f"   • Moyen: {sum(donnees_sat['temps'])/len(donnees_sat['temps']):.6f} s")
    print(f"   • Max: {max(donnees_sat['temps']):.6f} s (n={donnees_sat['variables'][donnees_sat['temps'].index(max(donnees_sat['temps']))]})")
    print(f"   • Min: {min(donnees_sat['temps']):.6f} s (n={donnees_sat['variables'][donnees_sat['temps'].index(min(donnees_sat['temps']))]})")
    
    # Mémoire
    print(f"\n💾 UTILISATION MÉMOIRE:")
    print(f"   • Moyenne: {sum(donnees_sat['memoire'])/len(donnees_sat['memoire']):.6f} Mo")
    print(f"   • Max: {max(donnees_sat['memoire']):.6f} Mo")
    print(f"   • Min: {min(donnees_sat['memoire']):.6f} Mo")
    
    # Taux de croissance
    if len(donnees_sat['variables']) >= 2:
        dernier_temps = donnees_sat['temps'][-1]
        avant_dernier_temps = donnees_sat['temps'][-2]
        croissance = (dernier_temps / avant_dernier_temps) if avant_dernier_temps > 0 else 0
        
        print(f"\n📈 CROISSANCE:")
        print(f"   • Facteur de croissance (derniers 2 points): {croissance:.2f}x")
    
    # Observations
    print(f"\n🔍 OBSERVATIONS CLÉS:")
    print(f"   1. Seule l'instance n=5 est SAT, toutes les autres sont UNSAT")
    print(f"   2. Le temps maximum survient à n=15, pas à n=20")
    print(f"   3. La mémoire reste très faible (< 0.002 Mo) pour toutes les instances")
    print(f"   4. Ratio clauses/variables moyen: {sum(donnees_sat['clauses'])/sum(donnees_sat['variables']):.2f}")
    
    print("\n" + "="*60)

def creer_tableau_resultats():
    """Crée un tableau formaté des résultats"""
    print("\n" + "="*80)
    print("📋 TABLEAU DES RÉSULTATS SAT")
    print("="*80)
    
    print("\n" + "-"*80)
    print(f"{'Fichier':<30} | {'Variables':<10} | {'Clauses':<10} | {'Temps (s)':<12} | {'Mémoire (Mo)':<12} | {'Résultat':<8}")
    print("-"*80)
    
    noms_fichiers = [
        "SAT_01_très petite_v5_c10.txt",
        "SAT_02_petite_v8_c16.txt", 
        "SAT_03_moyenne_v10_c20.txt",
        "SAT_04_moyenne+_v12_c24.txt",
        "SAT_05_grande_v15_c30.txt",
        "SAT_06_très grande_v20_c40.txt"
    ]
    
    for i in range(len(donnees_sat['variables'])):
        fichier = noms_fichiers[i]
        print(f"{fichier[:28]:<30} | "
              f"{donnees_sat['variables'][i]:<10} | "
              f"{donnees_sat['clauses'][i]:<10} | "
              f"{donnees_sat['temps'][i]:<12.6f} | "
              f"{donnees_sat['memoire'][i]:<12.6f} | "
              f"{donnees_sat['resultat'][i]:<8}")
    
    print("-"*80)

if __name__ == "__main__":
    print("🎨 CRÉATION DES GRAPHIQUES SAT")
    print("="*50)
    
    # Vérifier que les données sont remplies
    if not donnees_sat['variables']:
        print("⚠️  ATTENTION: Remplissez d'abord le dictionnaire 'donnees_sat' avec vos résultats!")
    else:
        # Afficher le tableau
        creer_tableau_resultats()
        
        # Créer tous les graphiques (exactement comme pour 3-SAT)
        graphique_temps_sat()
        graphique_memoire_sat()
        graphique_temps_clauses()
        graphique_comparaison_sat()
        graphique_croissance_exponentielle()
        
        # Générer analyse
        generer_analyse_sat()
        
        print("\n✅ TOUS LES GRAPHIQUES ONT ÉTÉ CRÉÉS !")
        print("   Fichiers générés:")
        print("   1. Graphique_Temps_SAT.png")
        print("   2. Graphique_Memoire_SAT.png")
        print("   3. Graphique_Temps_vs_Clauses_SAT.png")
        print("   4. Graphique_Comparaison_SAT.png")
        print("   5. Graphique_Croissance_SAT.png")
    
    input("\nAppuyez sur Entrée pour quitter...")