import matplotlib.pyplot as plt
import numpy as np

donnees_sat = {
    'variables': [5, 8, 10, 12, 15, 20],
    'clauses': [10, 16, 20, 24, 30, 40],
    'elements_ss': [30, 48, 60, 72, 90, 120],
    'cible_ss': [1.11113e+14, 1.11111e+23, 1.11111e+29, 1.11e+35, 1.11111e+44, 1.11111e+59],
    'temps': [0.00297, 0.007049, 0.007719, 0.011034, 0.022088, 0.040594],
    'memoire': [0.004127, 0.006001, 0.00736, 0.008671, 0.010594, 0.015813],
    'solution_valide': ['OUI', 'OUI', 'OUI', 'OUI', 'OUI', 'OUI']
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
    
    # Échelle logarithmique si les valeurs varient beaucoup
    if max(donnees_sat['temps']) / min(donnees_sat['temps']) > 100:
        plt.yscale('log')
        plt.ylabel('Temps (secondes) - échelle logarithmique', fontsize=13, fontweight='bold')
    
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
        plt.annotate(f'{y:.4f} Mo', (x, y), textcoords="offset points", 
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

def graphique_temps_elements():
    """Graphique 4: Temps vs Éléments de sous-ensemble"""
    plt.figure(figsize=(12, 7))
    
    plt.scatter(donnees_sat['elements_ss'], donnees_sat['temps'], 
                s=100, c='purple', alpha=0.7, edgecolors='black')
    
    # Ajouter une ligne de tendance
    if len(donnees_sat['elements_ss']) > 1:
        z = np.polyfit(donnees_sat['elements_ss'], donnees_sat['temps'], 1)
        p = np.poly1d(z)
        plt.plot(donnees_sat['elements_ss'], p(donnees_sat['elements_ss']), 
                "purple", linestyle='--', alpha=0.5, label=f'Tendance: y={z[0]:.2e}x+{z[1]:.2e}')
    
    plt.xlabel('Nombre d\'éléments de sous-ensemble', fontsize=13, fontweight='bold')
    plt.ylabel('Temps d\'exécution (secondes)', fontsize=13, fontweight='bold')
    plt.title('SAT - Temps en fonction des éléments de sous-ensemble', 
              fontsize=15, fontweight='bold', pad=20)
    
    plt.legend(fontsize=11)
    plt.grid(True, alpha=0.3, linestyle='--')
    
    # Ajouter étiquettes pour chaque point
    for i, (x, y) in enumerate(zip(donnees_sat['elements_ss'], donnees_sat['temps'])):
        plt.annotate(f'v={donnees_sat["variables"][i]}', (x, y), 
                    textcoords="offset points", xytext=(5,5), 
                    ha='left', fontsize=9)
    
    plt.tight_layout()
    plt.savefig('Graphique_Temps_vs_Elements_SAT.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("✅ Graphique 4 sauvegardé: Graphique_Temps_vs_Elements_SAT.png")

def graphique_comparaison_sat():
    """Graphique 5: Comparaison côte à côte"""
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
    print("✅ Graphique 5 sauvegardé: Graphique_Comparaison_SAT.png")

def graphique_croissance_exponentielle():
    """Graphique 6: Croissance exponentielle théorique vs pratique"""
    plt.figure(figsize=(12, 7))
    
    # Courbe théorique (2^n)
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
    print("✅ Graphique 6 sauvegardé: Graphique_Croissance_SAT.png")

def graphique_ratio_clauses_variables():
    """Graphique 7: Ratio clauses/variables"""
    plt.figure(figsize=(12, 7))
    
    # Calculer le ratio clauses/variables
    ratios = [c/v for c, v in zip(donnees_sat['clauses'], donnees_sat['variables'])]
    
    plt.bar(range(len(donnees_sat['variables'])), ratios, 
            color='orange', alpha=0.7, edgecolor='black')
    
    plt.xlabel('Instance SAT', fontsize=13, fontweight='bold')
    plt.ylabel('Ratio clauses/variables', fontsize=13, fontweight='bold')
    plt.title('SAT - Ratio clauses par variables pour chaque instance', 
              fontsize=15, fontweight='bold', pad=20)
    
    # Ajouter les étiquettes
    plt.xticks(range(len(donnees_sat['variables'])), 
               [f'SAT_{i+1:02d}' for i in range(len(donnees_sat['variables']))])
    
    # Ajouter les valeurs sur les barres
    for i, (v, ratio) in enumerate(zip(donnees_sat['variables'], ratios)):
        plt.annotate(f'{ratio:.2f}\nv={v}, c={donnees_sat["clauses"][i]}', 
                    (i, ratio), textcoords="offset points", 
                    xytext=(0,5), ha='center', fontsize=9)
    
    plt.grid(True, alpha=0.3, axis='y')
    plt.tight_layout()
    plt.savefig('Graphique_Ratio_SAT.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("✅ Graphique 7 sauvegardé: Graphique_Ratio_SAT.png")

def generer_analyse_sat():
    """Génère une analyse statistique des résultats SAT"""
    print("\n" + "="*60)
    print("📈 ANALYSE STATISTIQUE DES RÉSULTATS SAT")
    print("="*60)
    
    if not donnees_sat['variables']:
        print("❌ Aucune donnée disponible. Remplissez le dictionnaire donnees_sat.")
        return
    
    print(f"\n📊 Données analysées: {len(donnees_sat['variables'])} instances")
    print(f"   Variables: {min(donnees_sat['variables'])} à {max(donnees_sat['variables'])}")
    print(f"   Clauses: {min(donnees_sat['clauses'])} à {max(donnees_sat['clauses'])}")
    print(f"   Éléments SS: {min(donnees_sat['elements_ss'])} à {max(donnees_sat['elements_ss'])}")
    print(f"   Solutions valides: {donnees_sat['solution_valide'].count('OUI')}/{len(donnees_sat['solution_valide'])}")
    
    # Temps
    print(f"\n⏱️  TEMPS D'EXÉCUTION:")
    print(f"   • Moyen: {sum(donnees_sat['temps'])/len(donnees_sat['temps']):.6f} s")
    max_temps_idx = donnees_sat['temps'].index(max(donnees_sat['temps']))
    print(f"   • Max: {max(donnees_sat['temps']):.6f} s (n={donnees_sat['variables'][max_temps_idx]})")
    min_temps_idx = donnees_sat['temps'].index(min(donnees_sat['temps']))
    print(f"   • Min: {min(donnees_sat['temps']):.6f} s (n={donnees_sat['variables'][min_temps_idx]})")
    
    # Mémoire
    print(f"\n💾 UTILISATION MÉMOIRE:")
    print(f"   • Moyenne: {sum(donnees_sat['memoire'])/len(donnees_sat['memoire']):.6f} Mo")
    print(f"   • Max: {max(donnees_sat['memoire']):.6f} Mo (n={donnees_sat['variables'][donnees_sat['memoire'].index(max(donnees_sat['memoire']))]})")
    print(f"   • Min: {min(donnees_sat['memoire']):.6f} Mo")
    
    # Taux de croissance
    if len(donnees_sat['variables']) >= 2:
        dernier_temps = donnees_sat['temps'][-1]
        avant_dernier_temps = donnees_sat['temps'][-2]
        croissance = (dernier_temps / avant_dernier_temps) if avant_dernier_temps > 0 else 0
        
        print(f"\n📈 CROISSANCE:")
        print(f"   • Facteur de croissance (derniers 2 points): {croissance:.2f}x")
        print(f"   • Temps double quand n augmente de: {'~' + str(1/croissance) if croissance > 0 else 'N/A'} variables")
    
    # Ratio clauses/variables
    ratios = [c/v for c, v in zip(donnees_sat['clauses'], donnees_sat['variables'])]
    print(f"\n📐 RATIO CLAUSES/VARIABLES:")
    print(f"   • Moyen: {sum(ratios)/len(ratios):.2f}")
    print(f"   • Min: {min(ratios):.2f}")
    print(f"   • Max: {max(ratios):.2f}")
    
    # Observations
    print(f"\n🔍 OBSERVATIONS CLÉS:")
    print(f"   1. Toutes les instances ont une solution valide (100% de réussite)")
    print(f"   2. Le temps augmente de manière significative avec n")
    print(f"   3. La mémoire suit une croissance plus linéaire")
    print(f"   4. Ratio clauses/variables constant: {ratios[0]:.1f}")
    
    print("\n" + "="*60)

if __name__ == "__main__":
    print("🎨 CRÉATION DES GRAPHIQUES SAT")
    print("="*50)
    
    # Vérifier que les données sont remplies
    if not donnees_sat['variables']:
        print("⚠️  ATTENTION: Remplissez d'abord le dictionnaire 'donnees_sat' avec vos résultats!")
        print("   Exécutez votre benchmark SAT d'abord, puis copiez les données ici.")
    else:
        # Créer tous les graphiques
        graphique_temps_sat()
        graphique_memoire_sat()
        graphique_temps_clauses()
        graphique_temps_elements()
        graphique_comparaison_sat()
        graphique_croissance_exponentielle()
        graphique_ratio_clauses_variables()
        
        # Générer analyse
        generer_analyse_sat()
        
        print("\n✅ TOUS LES GRAPHIQUES ONT ÉTÉ CRÉÉS !")
        print("   Fichiers générés:")
        print("   1. Graphique_Temps_SAT.png")
        print("   2. Graphique_Memoire_SAT.png")
        print("   3. Graphique_Temps_vs_Clauses_SAT.png")
        print("   4. Graphique_Temps_vs_Elements_SAT.png")
        print("   5. Graphique_Comparaison_SAT.png")
        print("   6. Graphique_Croissance_SAT.png")
        print("   7. Graphique_Ratio_SAT.png")
    
    input("\nAppuyez sur Entrée pour quitter...")