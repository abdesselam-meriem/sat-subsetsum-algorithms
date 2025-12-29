#l'algorithm de SUBSETSUM par Backtracking 
def subset_sum_backtracking(S, T):
    

    def backtrack(index, current_sum, subset):
        # Cas 1 : solution trouvee
        if current_sum == T:
            return subset

        # Cas 2 : somme depassee ou fin de la liste
        if current_sum > T or index == len(S):
            return None

        # Choix 1 : inclure S[index]
        result = backtrack(
            index + 1,
            current_sum + S[index],
            subset + [S[index]]
        )
        if result is not None:
            return result

        # Choix 2 : ne pas inclure S[index]
        return backtrack(index + 1, current_sum, subset)

   
    return backtrack(0, 0, [])


