import matplotlib.pyplot as plt

donnees_3sat = {
    'variables': [5, 8, 10, 12, 15, 20],
    'clauses': [10, 16, 20, 24, 30, 40],
    'temps': [0.007907, 0.000359, 0.00064, 0.00075, 0.004478, 0.019975],
    'memoire': [0.001396, 0.002556, 0.003838, 0.005692, 0.006641, 0.006824]
}

def graphique_temps_3sat():
    """Graphique 1: Temps d'exécution 3-SAT"""
    plt.figure(figsize=(12, 7))
    
    plt.plot(donnees_3sat['variables'], donnees_3sat['temps'], 'b-o', 
             label='3-SAT Backtracking', linewidth=2, markersize=10, markerfacecolor='white')
    
    plt.xlabel('Nombre de variables (n)', fontsize=13, fontweight='bold')
    plt.ylabel('Temps d\'exécution (secondes)', fontsize=13, fontweight='bold')
    plt.title('3-SAT - Temps d\'exécution en fonction du nombre de variables', 
              fontsize=15, fontweight='bold', pad=20)
    
    plt.legend(fontsize=12, loc='upper left')
    plt.grid(True, alpha=0.3, linestyle='--')
    
    # Ajouter les valeurs sur les points
    for i, (x, y) in enumerate(zip(donnees_3sat['variables'], donnees_3sat['temps'])):
        plt.annotate(f'{y:.6f}', (x, y), textcoords="offset points", 
                    xytext=(0,10), ha='center', fontsize=9, color='blue')
    
    # Échelle logarithmique si les valeurs varient beaucoup
    if max(donnees_3sat['temps']) / min(donnees_3sat['temps']) > 100:
        plt.yscale('log')
        plt.ylabel('Temps (secondes) - échelle logarithmique', fontsize=13, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('Graphique_Temps_3SAT.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("✅ Graphique 1 sauvegardé: Graphique_Temps_3SAT.png")

def graphique_memoire_3sat():
    """Graphique 2: Utilisation mémoire 3-SAT"""
    plt.figure(figsize=(12, 7))
    
    plt.plot(donnees_3sat['variables'], donnees_3sat['memoire'], 'g-^', 
             label='3-SAT (Mémoire)', linewidth=2, markersize=10, markerfacecolor='white')
    
    plt.xlabel('Nombre de variables (n)', fontsize=13, fontweight='bold')
    plt.ylabel('Mémoire utilisée (Mo)', fontsize=13, fontweight='bold')
    plt.title('3-SAT - Utilisation mémoire en fonction du nombre de variables', 
              fontsize=15, fontweight='bold', pad=20)
    
    plt.legend(fontsize=12, loc='upper left')
    plt.grid(True, alpha=0.3, linestyle='--')
    
    # Ajouter les valeurs sur les points
    for i, (x, y) in enumerate(zip(donnees_3sat['variables'], donnees_3sat['memoire'])):
        plt.annotate(f'{y:.4f} Mo', (x, y), textcoords="offset points", 
                    xytext=(0,10), ha='center', fontsize=9, color='green')
    
    plt.tight_layout()
    plt.savefig('Graphique_Memoire_3SAT.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("✅ Graphique 2 sauvegardé: Graphique_Memoire_3SAT.png")

def graphique_temps_clauses():
    """Graphique 3: Temps vs Nombre de clauses"""
    plt.figure(figsize=(12, 7))
    
    plt.scatter(donnees_3sat['clauses'], donnees_3sat['temps'], 
                s=100, c='red', alpha=0.7, edgecolors='black')
    
    # Ajouter une ligne de tendance
    import numpy as np
    if len(donnees_3sat['clauses']) > 1:
        z = np.polyfit(donnees_3sat['clauses'], donnees_3sat['temps'], 1)
        p = np.poly1d(z)
        plt.plot(donnees_3sat['clauses'], p(donnees_3sat['clauses']), 
                "r--", alpha=0.5, label=f'Tendance: y={z[0]:.2e}x+{z[1]:.2e}')
    
    plt.xlabel('Nombre de clauses (m)', fontsize=13, fontweight='bold')
    plt.ylabel('Temps d\'exécution (secondes)', fontsize=13, fontweight='bold')
    plt.title('3-SAT - Temps en fonction du nombre de clauses', 
              fontsize=15, fontweight='bold', pad=20)
    
    plt.legend(fontsize=11)
    plt.grid(True, alpha=0.3, linestyle='--')
    
    # Ajouter étiquettes pour chaque point
    for i, (x, y) in enumerate(zip(donnees_3sat['clauses'], donnees_3sat['temps'])):
        plt.annotate(f'n={donnees_3sat["variables"][i]}', (x, y), 
                    textcoords="offset points", xytext=(5,5), 
                    ha='left', fontsize=9)
    
    plt.tight_layout()
    plt.savefig('Graphique_Temps_vs_Clauses_3SAT.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("✅ Graphique 3 sauvegardé: Graphique_Temps_vs_Clauses_3SAT.png")

def graphique_comparaison_3sat():
    """Graphique 4: Comparaison côte à côte"""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
    
    # Sous-graphique 1: Temps
    ax1.plot(donnees_3sat['variables'], donnees_3sat['temps'], 'b-o', 
             label='Temps', linewidth=2, markersize=8)
    ax1.set_xlabel('Nombre de variables (n)', fontsize=11, fontweight='bold')
    ax1.set_ylabel('Temps (secondes)', fontsize=11, fontweight='bold')
    ax1.set_title('Temps d\'exécution', fontsize=13, fontweight='bold')
    ax1.legend(fontsize=10)
    ax1.grid(True, alpha=0.3)
    
    # Sous-graphique 2: Mémoire
    ax2.plot(donnees_3sat['variables'], donnees_3sat['memoire'], 'g-^', 
             label='Mémoire', linewidth=2, markersize=8)
    ax2.set_xlabel('Nombre de variables (n)', fontsize=11, fontweight='bold')
    ax2.set_ylabel('Mémoire (Mo)', fontsize=11, fontweight='bold')
    ax2.set_title('Utilisation mémoire', fontsize=13, fontweight='bold')
    ax2.legend(fontsize=10)
    ax2.grid(True, alpha=0.3)
    
    plt.suptitle('3-SAT - Analyse des performances', 
                 fontsize=15, fontweight='bold', y=1.02)
    plt.tight_layout()
    plt.savefig('Graphique_Comparaison_3SAT.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("✅ Graphique 4 sauvegardé: Graphique_Comparaison_3SAT.png")

def graphique_croissance_exponentielle():
    """Graphique 5: Croissance exponentielle théorique vs pratique"""
    plt.figure(figsize=(12, 7))
    
    # Courbe théorique (2^n)
    n_values = range(min(donnees_3sat['variables']), max(donnees_3sat['variables']) + 1)
    theorique = [2**n for n in n_values]
    
    # Normaliser pour comparer avec le temps
    max_temps = max(donnees_3sat['temps'])
    max_theorique = max(theorique)
    theorique_normalise = [t/max_theorique * max_temps for t in theorique]
    
    # Courbe pratique (vos données)
    plt.plot(donnees_3sat['variables'], donnees_3sat['temps'], 'b-o', 
             label='Pratique (mesuré)', linewidth=2, markersize=10, markerfacecolor='white')
    
    # Courbe théorique
    plt.plot(n_values, theorique_normalise, 'r--', 
             label='Théorique (O(2^n))', linewidth=2, alpha=0.7)
    
    plt.xlabel('Nombre de variables (n)', fontsize=13, fontweight='bold')
    plt.ylabel('Temps d\'exécution (normalisé)', fontsize=13, fontweight='bold')
    plt.title('3-SAT - Croissance exponentielle: Pratique vs Théorique', 
              fontsize=15, fontweight='bold', pad=20)
    
    plt.legend(fontsize=12, loc='upper left')
    plt.grid(True, alpha=0.3, linestyle='--')
    plt.yscale('log')  # Échelle log pour voir l'exponentielle
    
    plt.tight_layout()
    plt.savefig('Graphique_Croissance_3SAT.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("✅ Graphique 5 sauvegardé: Graphique_Croissance_3SAT.png")

def generer_analyse_3sat():
    """Génère une analyse statistique des résultats 3-SAT"""
    print("\n" + "="*60)
    print("📈 ANALYSE STATISTIQUE DES RÉSULTATS 3-SAT")
    print("="*60)
    
    if not donnees_3sat['variables']:
        print("❌ Aucune donnée disponible. Remplissez le dictionnaire donnees_3sat.")
        return
    
    print(f"\n📊 Données analysées: {len(donnees_3sat['variables'])} instances")
    print(f"   Variables: {min(donnees_3sat['variables'])} à {max(donnees_3sat['variables'])}")
    print(f"   Clauses: {min(donnees_3sat['clauses'])} à {max(donnees_3sat['clauses'])}")
    
    # Temps
    print(f"\n⏱️  TEMPS D'EXÉCUTION:")
    print(f"   • Moyen: {sum(donnees_3sat['temps'])/len(donnees_3sat['temps']):.6f} s")
    print(f"   • Max: {max(donnees_3sat['temps']):.6f} s (n={donnees_3sat['variables'][donnees_3sat['temps'].index(max(donnees_3sat['temps']))]})")
    print(f"   • Min: {min(donnees_3sat['temps']):.6f} s (n={donnees_3sat['variables'][donnees_3sat['temps'].index(min(donnees_3sat['temps']))]})")
    
    # Mémoire
    print(f"\n💾 UTILISATION MÉMOIRE:")
    print(f"   • Moyenne: {sum(donnees_3sat['memoire'])/len(donnees_3sat['memoire']):.6f} Mo")
    print(f"   • Max: {max(donnees_3sat['memoire']):.6f} Mo")
    print(f"   • Min: {min(donnees_3sat['memoire']):.6f} Mo")
    
    # Taux de croissance
    if len(donnees_3sat['variables']) >= 2:
        dernier_temps = donnees_3sat['temps'][-1]
        avant_dernier_temps = donnees_3sat['temps'][-2]
        croissance = (dernier_temps / avant_dernier_temps) if avant_dernier_temps > 0 else 0
        
        print(f"\n📈 CROISSANCE:")
        print(f"   • Facteur de croissance (derniers 2 points): {croissance:.2f}x")
        print(f"   • Temps double quand n augmente de: {'~' + str(1/croissance) if croissance > 0 else 'N/A'} variables")
    
    # Observations
    print(f"\n🔍 OBSERVATIONS CLÉS:")
    print(f"   1. Le temps augmente exponentiellement avec n (comportement NP-complet)")
    print(f"   2. La mémoire croît plus linéairement que le temps")
    print(f"   3. Ratio clauses/variables moyen: {sum(donnees_3sat['clauses'])/sum(donnees_3sat['variables']):.2f}")
    
    print("\n" + "="*60)

if __name__ == "__main__":
    print("🎨 CRÉATION DES GRAPHIQUES 3-SAT")
    print("="*50)
    
    # Vérifier que les données sont remplies
    if not donnees_3sat['variables']:
        print("⚠️  ATTENTION: Remplissez d'abord le dictionnaire 'donnees_3sat' avec vos résultats!")
        print("   Exécutez votre benchmark 3-SAT d'abord, puis copiez les données ici.")
    else:
        # Créer tous les graphiques
        graphique_temps_3sat()
        graphique_memoire_3sat()
        graphique_temps_clauses()
        graphique_comparaison_3sat()
        graphique_croissance_exponentielle()
        
        # Générer analyse
        generer_analyse_3sat()
        
        print("\n✅ TOUS LES GRAPHIQUES ONT ÉTÉ CRÉÉS !")
        print("   Fichiers générés:")
        print("   1. Graphique_Temps_3SAT.png")
        print("   2. Graphique_Memoire_3SAT.png")
        print("   3. Graphique_Temps_vs_Clauses_3SAT.png")
        print("   4. Graphique_Comparaison_3SAT.png")
        print("   5. Graphique_Croissance_3SAT.png")
    
    input("\nAppuyez sur Entrée pour quitter...")