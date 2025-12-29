import matplotlib.pyplot as plt

# VOS DONNÉES
donnees = {
    'elements': [5, 8, 10, 12, 15, 18, 20],
    'temps_bt': [0.00007, 0.000043, 0.000015, 0.000143, 0.003901, 0.000146, 0.000547],
    'temps_dp': [0.000119, 0.000134, 0.000176, 0.000397, 0.018426, 0.000201, 0.00291],
    'mem_bt': [0.000351, 0.000351, 0.000282, 0.000618, 0.001518, 0.000298, 0.000877],
    'mem_dp': [0.004105, 0.005646, 0.007912, 0.01889, 0.097527, 0.008331, 0.052773]
}

def graphique_temps_subsetsum():
    """Graphique 1: Temps d'exécution SUBSETSUM"""
    plt.figure(figsize=(12, 7))
    
    plt.plot(donnees['elements'], donnees['temps_bt'], 'b-o', 
             label='Backtracking', linewidth=2, markersize=10, markerfacecolor='white')
    plt.plot(donnees['elements'], donnees['temps_dp'], 'r-s', 
             label='Programmation Dynamique', linewidth=2, markersize=10, markerfacecolor='white')
    
    plt.xlabel('Nombre d\'éléments (n)', fontsize=13, fontweight='bold')
    plt.ylabel('Temps d\'exécution (secondes)', fontsize=13, fontweight='bold')
    plt.title('SUBSETSUM - Comparaison des temps d\'exécution\nBacktracking vs Programmation Dynamique', 
              fontsize=15, fontweight='bold', pad=20)
    
    plt.legend(fontsize=12, loc='upper left')
    plt.grid(True, alpha=0.3, linestyle='--')
    
    # Ajouter les valeurs sur les points
    for i, (x, y) in enumerate(zip(donnees['elements'], donnees['temps_bt'])):
        plt.annotate(f'{y:.6f}', (x, y), textcoords="offset points", 
                    xytext=(0,10), ha='center', fontsize=9, color='blue')
    
    for i, (x, y) in enumerate(zip(donnees['elements'], donnees['temps_dp'])):
        plt.annotate(f'{y:.6f}', (x, y), textcoords="offset points", 
                    xytext=(0,-15), ha='center', fontsize=9, color='red')
    
    plt.tight_layout()
    plt.savefig('Graphique_Temps_SUBSETSUM.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("✅ Graphique 1 sauvegardé: Graphique_Temps_SUBSETSUM.png")

def graphique_memoire_subsetsum():
    """Graphique 2: Utilisation mémoire SUBSETSUM"""
    plt.figure(figsize=(12, 7))
    
    plt.plot(donnees['elements'], donnees['mem_bt'], 'g-^', 
             label='Backtracking (Mémoire)', linewidth=2, markersize=10, markerfacecolor='white')
    plt.plot(donnees['elements'], donnees['mem_dp'], 'm-D', 
             label='Programmation Dynamique (Mémoire)', linewidth=2, markersize=10, markerfacecolor='white')
    
    plt.xlabel('Nombre d\'éléments (n)', fontsize=13, fontweight='bold')
    plt.ylabel('Mémoire utilisée (Mo)', fontsize=13, fontweight='bold')
    plt.title('SUBSETSUM - Comparaison de l\'utilisation mémoire\nBacktracking vs Programmation Dynamique', 
              fontsize=15, fontweight='bold', pad=20)
    
    plt.legend(fontsize=12, loc='upper left')
    plt.grid(True, alpha=0.3, linestyle='--')
    
    # Ajouter les valeurs sur les points
    for i, (x, y) in enumerate(zip(donnees['elements'], donnees['mem_bt'])):
        plt.annotate(f'{y:.4f} Mo', (x, y), textcoords="offset points", 
                    xytext=(0,10), ha='center', fontsize=9, color='green')
    
    for i, (x, y) in enumerate(zip(donnees['elements'], donnees['mem_dp'])):
        plt.annotate(f'{y:.4f} Mo', (x, y), textcoords="offset points", 
                    xytext=(0,-15), ha='center', fontsize=9, color='purple')
    
    plt.tight_layout()
    plt.savefig('Graphique_Memoire_SUBSETSUM.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("✅ Graphique 2 sauvegardé: Graphique_Memoire_SUBSETSUM.png")

def graphique_comparaison_subsetsum():
    """Graphique 3: Comparaison côte à côte"""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
    
    # Sous-graphique 1: Temps
    ax1.plot(donnees['elements'], donnees['temps_bt'], 'b-o', 
             label='Backtracking', linewidth=2, markersize=8)
    ax1.plot(donnees['elements'], donnees['temps_dp'], 'r-s', 
             label='Programmation Dynamique', linewidth=2, markersize=8)
    ax1.set_xlabel('Nombre d\'éléments (n)', fontsize=11, fontweight='bold')
    ax1.set_ylabel('Temps (secondes)', fontsize=11, fontweight='bold')
    ax1.set_title('Temps d\'exécution', fontsize=13, fontweight='bold')
    ax1.legend(fontsize=10)
    ax1.grid(True, alpha=0.3)
    
    # Sous-graphique 2: Mémoire
    ax2.plot(donnees['elements'], donnees['mem_bt'], 'g-^', 
             label='Backtracking', linewidth=2, markersize=8)
    ax2.plot(donnees['elements'], donnees['mem_dp'], 'm-D', 
             label='Programmation Dynamique', linewidth=2, markersize=8)
    ax2.set_xlabel('Nombre d\'éléments (n)', fontsize=11, fontweight='bold')
    ax2.set_ylabel('Mémoire (Mo)', fontsize=11, fontweight='bold')
    ax2.set_title('Utilisation mémoire', fontsize=13, fontweight='bold')
    ax2.legend(fontsize=10)
    ax2.grid(True, alpha=0.3)
    
    plt.suptitle('SUBSETSUM - Analyse comparative des performances', 
                 fontsize=15, fontweight='bold', y=1.02)
    plt.tight_layout()
    plt.savefig('Graphique_Comparaison_SUBSETSUM.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("✅ Graphique 3 sauvegardé: Graphique_Comparaison_SUBSETSUM.png")

def graphique_ratio_subsetsum():
    """Graphique 4: Ratio DP/BT"""
    # Calculer les ratios
    ratio_temps = [dp/bt if bt > 0 else 0 for bt, dp in zip(donnees['temps_bt'], donnees['temps_dp'])]
    ratio_mem = [dp/bt if bt > 0 else 0 for bt, dp in zip(donnees['mem_bt'], donnees['mem_dp'])]
    
    plt.figure(figsize=(14, 6))
    
    x_pos = range(len(donnees['elements']))
    width = 0.35
    
    # Barres pour ratio temps
    bars1 = plt.bar([p - width/2 for p in x_pos], ratio_temps, width, 
                    label='Ratio Temps (DP/BT)', color='skyblue', alpha=0.8)
    
    # Barres pour ratio mémoire
    bars2 = plt.bar([p + width/2 for p in x_pos], ratio_mem, width, 
                    label='Ratio Mémoire (DP/BT)', color='lightcoral', alpha=0.8)
    
    plt.xlabel('Instance (taille)', fontsize=12, fontweight='bold')
    plt.ylabel('Ratio DP / Backtracking', fontsize=12, fontweight='bold')
    plt.title('SUBSETSUM - Ratio des performances\nProgrammation Dynamique / Backtracking', 
              fontsize=14, fontweight='bold')
    
    plt.xticks(x_pos, [f'n={n}' for n in donnees['elements']])
    plt.axhline(y=1, color='red', linestyle='--', linewidth=1, alpha=0.5, label='Seuil d\'égalité (1)')
    
    # Ajouter les valeurs sur les barres
    for bars in [bars1, bars2]:
        for bar in bars:
            height = bar.get_height()
            plt.text(bar.get_x() + bar.get_width()/2., height,
                    f'{height:.1f}x', ha='center', va='bottom' if height < 10 else 'top', 
                    fontsize=9)
    
    plt.legend(fontsize=10)
    plt.grid(True, alpha=0.3, axis='y')
    plt.tight_layout()
    plt.savefig('Graphique_Ratio_SUBSETSUM.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("✅ Graphique 4 sauvegardé: Graphique_Ratio_SUBSETSUM.png")

def generer_analyse_statistique():
    """Génère une analyse statistique des résultats"""
    print("\n" + "="*60)
    print("📈 ANALYSE STATISTIQUE DES RÉSULTATS SUBSETSUM")
    print("="*60)
    
    # Calculs statistiques
    print(f"\n📊 Données analysées: {len(donnees['elements'])} instances")
    print(f"   Taille: {min(donnees['elements'])} à {max(donnees['elements'])} éléments")
    
    # Temps
    print(f"\n⏱️  TEMPS D'EXÉCUTION:")
    print(f"   • Backtracking moyen: {sum(donnees['temps_bt'])/len(donnees['temps_bt']):.6f} s")
    print(f"   • Prog. Dynamique moyen: {sum(donnees['temps_dp'])/len(donnees['temps_dp']):.6f} s")
    print(f"   • Ratio moyen DP/BT: {sum(donnees['temps_dp'])/sum(donnees['temps_bt']):.2f}x")
    
    # Mémoire
    print(f"\n💾 UTILISATION MÉMOIRE:")
    print(f"   • Backtracking moyen: {sum(donnees['mem_bt'])/len(donnees['mem_bt']):.6f} Mo")
    print(f"   • Prog. Dynamique moyen: {sum(donnees['mem_dp'])/len(donnees['mem_dp']):.6f} Mo")
    print(f"   • Ratio moyen DP/BT: {sum(donnees['mem_dp'])/sum(donnees['mem_bt']):.2f}x")
    
    # Observations
    print(f"\n🔍 OBSERVATIONS CLÉS:")
    print(f"   1. Prog. Dynamique est {donnees['temps_dp'][-1]/donnees['temps_bt'][-1]:.1f}x plus lente que Backtracking pour n=20")
    print(f"   2. Prog. Dynamique utilise {donnees['mem_dp'][-1]/donnees['mem_bt'][-1]:.1f}x plus de mémoire pour n=20")
    print(f"   3. Instance n=15 (T=794) est la plus coûteuse en temps pour DP")
    print(f"   4. La mémoire DP croît rapidement avec la cible T")
    
    print("\n" + "="*60)

if __name__ == "__main__":
    print("🎨 CRÉATION DES GRAPHIQUES SUBSETSUM")
    print("="*50)
    
    # Créer tous les graphiques
    graphique_temps_subsetsum()
    graphique_memoire_subsetsum()
    graphique_comparaison_subsetsum()
    graphique_ratio_subsetsum()
    
    # Générer analyse
    generer_analyse_statistique()
    
    print("\n✅ TOUS LES GRAPHIQUES ONT ÉTÉ CRÉÉS !")
    print("   Fichiers générés:")
    print("   1. Graphique_Temps_SUBSETSUM.png")
    print("   2. Graphique_Memoire_SUBSETSUM.png")
    print("   3. Graphique_Comparaison_SUBSETSUM.png")
    print("   4. Graphique_Ratio_SUBSETSUM.png")
    
    input("\nAppuyez sur Entrée pour quitter...")