# l'algorithm de SUBSETSUM par Programmation Dynamique
def subset_sum_dp(S, T):
    n = len(S)
    
    # Creation de la table DP 
    dp = [[False] * (T + 1) for _ in range(n + 1)]
    
    # Somme 0 est toujours possible avec 0 element
    for i in range(n + 1):
        dp[i][0] = True

    # Remplissage de la table
    for i in range(1, n + 1):
        for t in range(1, T + 1):
            if t < S[i - 1]:
                dp[i][t] = dp[i - 1][t]  
            else:
                dp[i][t] = dp[i - 1][t] or dp[i - 1][t - S[i - 1]]  

    # Verifier si une solution existe
    if not dp[n][T]:
       
        return None

    # Reconstruction d'un sous-ensemble si solution existe
    subset = []
    t = T
    i = n
    while t > 0 and i > 0:
        if dp[i][t] and not dp[i - 1][t]:
            subset.append(S[i - 1])
            t -= S[i - 1]
        i -= 1

    subset.reverse() 

   

    return subset
