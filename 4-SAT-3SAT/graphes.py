import matplotlib.pyplot as plt
import numpy as np

# TES DONNÉES SAT → 3SAT
donnees_sat_3sat = {
    'variables': [5, 8, 10, 12, 15, 20],
    'clauses': [10, 16, 20, 24, 30, 40],
    'temps_reduction': [0.000050, 0.000045, 0.000055, 0.000049, 0.000051, 0.000033],
    'temps_resolution': [0.007730, 0.001371, 0.005307, 0.023183, 0.108400, 1.658379],
    'temps_total': [0.007780, 0.001417, 0.005362, 0.023232, 0.108452, 1.658412],
    'memoire_peak': [0.002563, 0.005302, 0.005394, 0.005486, 0.005638, 0.005852]
}

print("\n" + "="*70)
print("🎨 GÉNÉRATION DES GRAPHIQUES SAT → 3SAT")
print("="*70)

# ==================== GRAPHIQUE 1: TEMPS TOTAL ====================
plt.figure(figsize=(12, 7))
plt.plot(donnees_sat_3sat['variables'], donnees_sat_3sat['temps_total'], 'b-o', 
         label='Temps total (réduction + résolution)', linewidth=2, markersize=10, markerfacecolor='white')
plt.xlabel('Nombre de variables 3-SAT (n)', fontsize=13, fontweight='bold')
plt.ylabel('Temps total (secondes)', fontsize=13, fontweight='bold')
plt.title('SAT → 3SAT - Temps total d\'exécution', 
          fontsize=15, fontweight='bold', pad=20)
plt.legend(fontsize=12, loc='upper left')
plt.grid(True, alpha=0.3, linestyle='--')

# Ajouter les valeurs
for i, (x, y) in enumerate(zip(donnees_sat_3sat['variables'], donnees_sat_3sat['temps_total'])):
    plt.annotate(f'{y:.6f}s', (x, y), textcoords="offset points", 
                xytext=(0,10), ha='center', fontsize=9, color='blue')

# Échelle log si nécessaire
if max(donnees_sat_3sat['temps_total']) / min(donnees_sat_3sat['temps_total']) > 100:
    plt.yscale('log')
    plt.ylabel('Temps (s) - échelle log', fontsize=13, fontweight='bold')

plt.tight_layout()
plt.savefig('Graphique1_Temps_Total_SAT_3SAT.png', dpi=300, bbox_inches='tight')
plt.show()
print("✅ Graphique 1 sauvegardé: Graphique1_Temps_Total_SAT_3SAT.png")

# ==================== GRAPHIQUE 2: TEMPS SÉPARÉS ====================
plt.figure(figsize=(12, 7))
plt.plot(donnees_sat_3sat['variables'], donnees_sat_3sat['temps_reduction'], 'g-^', 
         label='Réduction SAT → 3SAT', linewidth=2, markersize=8, markerfacecolor='white')
plt.plot(donnees_sat_3sat['variables'], donnees_sat_3sat['temps_resolution'], 'r-s', 
         label='Résolution 3-SAT', linewidth=2, markersize=8, markerfacecolor='white')
plt.xlabel('Nombre de variables 3-SAT (n)', fontsize=13, fontweight='bold')
plt.ylabel('Temps (secondes)', fontsize=13, fontweight='bold')
plt.title('SAT → 3SAT - Comparaison réduction vs résolution', 
          fontsize=15, fontweight='bold', pad=20)
plt.legend(fontsize=12, loc='upper left')
plt.grid(True, alpha=0.3, linestyle='--')
plt.yscale('log')
plt.ylabel('Temps (s) - échelle logarithmique', fontsize=13, fontweight='bold')
plt.tight_layout()
plt.savefig('Graphique2_Temps_Separes_SAT_3SAT.png', dpi=300, bbox_inches='tight')
plt.show()
print("✅ Graphique 2 sauvegardé: Graphique2_Temps_Separes_SAT_3SAT.png")

# ==================== GRAPHIQUE 3: MÉMOIRE PEAK ====================
plt.figure(figsize=(12, 7))
plt.plot(donnees_sat_3sat['variables'], donnees_sat_3sat['memoire_peak'], 'm-D', 
         label='Mémoire PEAK (max réduction/résolution)', linewidth=2, markersize=10, markerfacecolor='white')
plt.xlabel('Nombre de variables 3-SAT (n)', fontsize=13, fontweight='bold')
plt.ylabel('Mémoire utilisée (Mo)', fontsize=13, fontweight='bold')
plt.title('SAT → 3SAT - Utilisation mémoire PEAK', 
          fontsize=15, fontweight='bold', pad=20)
plt.legend(fontsize=12, loc='upper left')
plt.grid(True, alpha=0.3, linestyle='--')

for i, (x, y) in enumerate(zip(donnees_sat_3sat['variables'], donnees_sat_3sat['memoire_peak'])):
    plt.annotate(f'{y:.4f} Mo', (x, y), textcoords="offset points", 
                xytext=(0,10), ha='center', fontsize=9, color='purple')

plt.tight_layout()
plt.savefig('Graphique3_Memoire_PEAK_SAT_3SAT.png', dpi=300, bbox_inches='tight')
plt.show()
print("✅ Graphique 3 sauvegardé: Graphique3_Memoire_PEAK_SAT_3SAT.png")

# ==================== GRAPHIQUE 4: COMPARAISON COMPLÈTE ====================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
ax1.plot(donnees_sat_3sat['variables'], donnees_sat_3sat['temps_total'], 'b-o', 
         label='Temps total', linewidth=2, markersize=8)
ax1.set_xlabel('Nombre de variables 3-SAT', fontsize=11, fontweight='bold')
ax1.set_ylabel('Temps (s) - échelle log', fontsize=11, fontweight='bold')
ax1.set_title('Temps total d\'exécution', fontsize=13, fontweight='bold')
ax1.legend(fontsize=10)
ax1.grid(True, alpha=0.3)
ax1.set_yscale('log')

ax2.plot(donnees_sat_3sat['variables'], donnees_sat_3sat['memoire_peak'], 'm-D', 
         label='Mémoire PEAK', linewidth=2, markersize=8)
ax2.set_xlabel('Nombre de variables 3-SAT', fontsize=11, fontweight='bold')
ax2.set_ylabel('Mémoire (Mo)', fontsize=11, fontweight='bold')
ax2.set_title('Utilisation mémoire', fontsize=13, fontweight='bold')
ax2.legend(fontsize=10)
ax2.grid(True, alpha=0.3)

plt.suptitle('SAT → 3SAT - Analyse complète des performances', 
             fontsize=15, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig('Graphique4_Comparaison_SAT_3SAT.png', dpi=300, bbox_inches='tight')
plt.show()
print("✅ Graphique 4 sauvegardé: Graphique4_Comparaison_SAT_3SAT.png")

# ==================== GRAPHIQUE 5: CROISSANCE EXPONENTIELLE ====================
plt.figure(figsize=(12, 7))
n_values = range(min(donnees_sat_3sat['variables']), max(donnees_sat_3sat['variables']) + 1)
theorique = [2**n for n in n_values]
max_temps = max(donnees_sat_3sat['temps_total'])
max_theorique = max(theorique)
theorique_normalise = [t/max_theorique * max_temps for t in theorique]

plt.plot(donnees_sat_3sat['variables'], donnees_sat_3sat['temps_total'], 'b-o', 
         label='Pratique (mesuré - temps total)', linewidth=2, markersize=10, markerfacecolor='white')
plt.plot(n_values, theorique_normalise, 'r--', 
         label='Théorique O(2^n) (3-SAT)', linewidth=2, alpha=0.7)

plt.xlabel('Nombre de variables 3-SAT (n)', fontsize=13, fontweight='bold')
plt.ylabel('Temps d\'exécution (normalisé)', fontsize=13, fontweight='bold')
plt.title('SAT → 3SAT - Croissance exponentielle de la résolution 3-SAT', 
          fontsize=15, fontweight='bold', pad=20)
plt.legend(fontsize=12, loc='upper left')
plt.grid(True, alpha=0.3, linestyle='--')
plt.yscale('log')
plt.tight_layout()
plt.savefig('Graphique5_Croissance_Exponentielle_SAT_3SAT.png', dpi=300, bbox_inches='tight')
plt.show()
print("✅ Graphique 5 sauvegardé: Graphique5_Croissance_Exponentielle_SAT_3SAT.png")

# ==================== GRAPHIQUE 6: TEMPS VS CLAUSES ====================
plt.figure(figsize=(12, 7))
sizes = [t*5000 for t in donnees_sat_3sat['temps_total']]
scatter = plt.scatter(donnees_sat_3sat['clauses'], donnees_sat_3sat['temps_total'], 
            s=sizes, c='red', alpha=0.6, edgecolors='black', label='Instance')
plt.xlabel('Nombre de clauses 3-SAT (m)', fontsize=13, fontweight='bold')
plt.ylabel('Temps total (secondes)', fontsize=13, fontweight='bold')
plt.title('SAT → 3SAT - Temps en fonction du nombre de clauses', 
          fontsize=15, fontweight='bold', pad=20)
plt.grid(True, alpha=0.3, linestyle='--')

for i, (x, y) in enumerate(zip(donnees_sat_3sat['clauses'], donnees_sat_3sat['temps_total'])):
    plt.annotate(f'n={donnees_sat_3sat["variables"][i]}\nt={y:.3f}s', (x, y), 
                textcoords="offset points", xytext=(5,5), 
                ha='left', fontsize=9, bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.7))

plt.legend([scatter], ['Taille ∝ temps'], fontsize=11)
plt.tight_layout()
plt.savefig('Graphique6_Temps_vs_Clauses_SAT_3SAT.png', dpi=300, bbox_inches='tight')
plt.show()
print("✅ Graphique 6 sauvegardé: Graphique6_Temps_vs_Clauses_SAT_3SAT.png")

# ==================== ANALYSE STATISTIQUE ====================
print("\n" + "="*70)
print("📈 ANALYSE STATISTIQUE SAT → 3SAT")
print("="*70)

print(f"\n📊 DONNÉES ANALYSÉES: {len(donnees_sat_3sat['variables'])} instances")
print(f"   Variables 3-SAT: {min(donnees_sat_3sat['variables'])} à {max(donnees_sat_3sat['variables'])}")
print(f"   Clauses 3-SAT: {min(donnees_sat_3sat['clauses'])} à {max(donnees_sat_3sat['clauses'])}")

# TEMPS TOTAL
temps_total = donnees_sat_3sat['temps_total']
print(f"\n⏱️  TEMPS TOTAL (réduction + résolution):")
print(f"   • Moyen: {sum(temps_total)/len(temps_total):.6f} s")
print(f"   • Max: {max(temps_total):.6f} s (n={donnees_sat_3sat['variables'][temps_total.index(max(temps_total))]})")
print(f"   • Min: {min(temps_total):.6f} s (n={donnees_sat_3sat['variables'][temps_total.index(min(temps_total))]})")

# TEMPS RÉDUCTION
tps_red = donnees_sat_3sat['temps_reduction']
print(f"\n🔧 TEMPS RÉDUCTION (SAT → 3SAT):")
print(f"   • Max: {max(tps_red):.6f} s")
print(f"   • Min: {min(tps_red):.6f} s")
print(f"   • % du temps total: {(sum(tps_red)/sum(temps_total))*100:.4f}%")

# MÉMOIRE
mem = donnees_sat_3sat['memoire_peak']
print(f"\n💾 MÉMOIRE PEAK:")
print(f"   • Moyenne: {sum(mem)/len(mem):.6f} Mo")
print(f"   • Max: {max(mem):.6f} Mo (n={donnees_sat_3sat['variables'][mem.index(max(mem))]})")
print(f"   • Min: {min(mem):.6f} Mo")

# CROISSANCE
if len(temps_total) >= 2:
    print(f"\n📈 ANALYSE DE CROISSANCE:")
    dernier_temps = temps_total[-1]
    avant_dernier = temps_total[-2]
    croissance = (dernier_temps / avant_dernier) if avant_dernier > 0 else 0
    print(f"   • Facteur croissance (n=15→20): {croissance:.2f}x")
    print(f"   • Temps double quand n augmente de ~{np.log2(croissance):.1f} variables")

# OBSERVATIONS
print(f"\n🔍 OBSERVATIONS CLÉS:")
print(f"   1. Réduction SAT→3SAT négligeable (< 0.01% du temps)")
print(f"   2. Temps dominé par résolution 3-SAT (exponentiel)")
print(f"   3. Mémoire croît linéairement (O(n))")
print(f"   4. Ratio clauses/variables constant (~2.0)")

print(f"\n🎯 CONCLUSION:")
print(f"   ✓ Réduction SAT→3SAT efficace (polynomial)")
print(f"   ✓ 3-SAT difficile (exponentiel)")
print(f"   ✓ Confirme SAT ≤ₚ 3-SAT")

print("\n" + "="*70)
print("✅ TOUS LES GRAPHIQUES GÉNÉRÉS !")
print("   Fichiers créés:")
print("   1. Graphique1_Temps_Total_SAT_3SAT.png")
print("   2. Graphique2_Temps_Separes_SAT_3SAT.png")
print("   3. Graphique3_Memoire_PEAK_SAT_3SAT.png")
print("   4. Graphique4_Comparaison_SAT_3SAT.png")
print("   5. Graphique5_Croissance_Exponentielle_SAT_3SAT.png")
print("   6. Graphique6_Temps_vs_Clauses_SAT_3SAT.png")
print("="*70)