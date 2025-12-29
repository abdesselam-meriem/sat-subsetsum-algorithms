import time
import sys
import tracemalloc
from typing import List, Dict, Tuple, Optional, Set


class ThreeSATSolver:
    #Solveur pour le problème 3-SAT utilisant l'algorithme de backtracking
    #avec optimisations (unit propagation, pure literal elimination)
    
    def __init__(self, clauses: List[List[int]], num_variables: int):
        #Initialize 3-SAT solver
        #Args:
            #clauses: Liste de clauses, chaque clause est une liste de 3 littéraux
                    #Un littéral positif est représenté par un entier positif (ex: 1 pour x1)
                    #Un littéral négatif est représenté par un entier négatif (ex: -2 pour ¬x2)
            #num_variables: Nombre total de variables

        self.clauses = clauses
        self.num_variables = num_variables
        self.assignment = {}  # Dict: variable -> True/False
        self.stats = {
            'backtracks': 0,
            'decisions': 0,
            'unit_propagations': 0,
            'pure_literals': 0
        }
    
    def solve(self) -> Tuple[bool, Optional[Dict[int, bool]], dict]:
        #Résout le problème 3-SAT
        
        #Returns: (satisfiable, assignment, stats)
          #satisfiable: True si une solution existe
          #assignment: Dictionnaire variable -> valeur (si satisfiable)
          #stats: Statistiques d'exécution

        tracemalloc.start()
        start_time = time.time()
        
        result = self._dpll(self.clauses.copy(), {})
        
        end_time = time.time()
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        
        self.stats['time'] = end_time - start_time
        self.stats['memory_peak'] = peak / 1024  # KB
        
        if result:
            # Compléter l'affectation avec les variables non assignées
            complete_assignment = self._complete_assignment(self.assignment)
            return True, complete_assignment, self.stats
        return False, None, self.stats
    
    def _complete_assignment(self, assignment: Dict[int, bool]) -> Dict[int, bool]:
        #Complète l'affectation avec les variables non assignées (mises à False par défaut)

        complete = assignment.copy()
        for var in range(1, self.num_variables + 1):
            if var not in complete:
                complete[var] = False
        return complete
    
    def _dpll(self, clauses: List[List[int]], assignment: Dict[int, bool]) -> bool:
        #Algorithme DPLL (Davis-Putnam-Logemann-Loveland)
        
        # Simplifier les clauses avec l'affectation actuelle
        simplified = self._simplify_clauses(clauses, assignment)
        
        # Cas de base: toutes les clauses sont satisfaites
        if not simplified:
            self.assignment = assignment.copy()
            return True
        
        # Cas de base: clause vide (contradiction)
        if [] in simplified:
            return False
        
        # Unit propagation: chercher les clauses avec un seul littéral
        unit_clause = self._find_unit_clause(simplified)
        if unit_clause:
            self.stats['unit_propagations'] += 1
            literal = unit_clause[0]
            var = abs(literal)
            val = literal > 0
            new_assignment = assignment.copy()
            new_assignment[var] = val
            return self._dpll(simplified, new_assignment)
        
        # Pure literal elimination: chercher les littéraux qui apparaissent toujours avec la même polarité
        pure_literal = self._find_pure_literal(simplified)
        if pure_literal:
            self.stats['pure_literals'] += 1
            var = abs(pure_literal)
            val = pure_literal > 0
            new_assignment = assignment.copy()
            new_assignment[var] = val
            return self._dpll(simplified, new_assignment)
        
        # Choisir une variable non assignée
        var = self._choose_variable(simplified, assignment)
        if var is None:
            return False
        
        # Essayer d'assigner True
        self.stats['decisions'] += 1
        new_assignment = assignment.copy()
        new_assignment[var] = True
        if self._dpll(simplified, new_assignment):
            return True
        
        # Backtrack: essayer d'assigner False
        self.stats['backtracks'] += 1
        new_assignment = assignment.copy()
        new_assignment[var] = False
        return self._dpll(simplified, new_assignment)
    
    def _simplify_clauses(self, clauses: List[List[int]], assignment: Dict[int, bool]) -> List[List[int]]:
        #Simplifie les clauses en fonction de l'affectation courante

        simplified = []
        for clause in clauses:
            satisfied = False
            new_clause = []
            
            for literal in clause:
                var = abs(literal)
                if var in assignment:
                    # Si le littéral est vrai, la clause est satisfaite
                    if (literal > 0 and assignment[var]) or (literal < 0 and not assignment[var]):
                        satisfied = True
                        break
                    # Sinon, le littéral est faux, on l'ignore
                else:
                    new_clause.append(literal)
            
            if not satisfied:
                simplified.append(new_clause)
        
        return simplified
    
    def _find_unit_clause(self, clauses: List[List[int]]) -> Optional[List[int]]:
        #Trouve une clause unitaire (avec un seul littéral)
        
        for clause in clauses:
            if len(clause) == 1:
                return clause
        return None
    
    def _find_pure_literal(self, clauses: List[List[int]]) -> Optional[int]:
        #Trouve un littéral pur (qui apparaît toujours avec la même polarité)

        literal_count = {}
        for clause in clauses:
            for literal in clause:
                var = abs(literal)
                if var not in literal_count:
                    literal_count[var] = {'pos': 0, 'neg': 0}
                if literal > 0:
                    literal_count[var]['pos'] += 1
                else:
                    literal_count[var]['neg'] += 1
        
        for var, counts in literal_count.items():
            if counts['pos'] > 0 and counts['neg'] == 0:
                return var
            if counts['neg'] > 0 and counts['pos'] == 0:
                return -var
        
        return None
    
    def _choose_variable(self, clauses: List[List[int]], assignment: Dict[int, bool]) -> Optional[int]:
        #Choisit la prochaine variable à assigner (heuristique: variable la plus fréquente)
        
        var_freq = {}
        for clause in clauses:
            for literal in clause:
                var = abs(literal)
                if var not in assignment:
                    var_freq[var] = var_freq.get(var, 0) + 1
        
        if not var_freq:
            return None
        
        return max(var_freq, key=var_freq.get)


class ThreeSATVerifier:
    #Vérificateur pour le problème 3-SAT
    
    @staticmethod
    def verify(clauses: List[List[int]], assignment: Dict[int, bool]) -> Tuple[bool, dict]:
        #Vérifie si une affectation satisfait toutes les clauses
        
        #Args:
            #clauses: Liste de clauses 3-SAT
            #assignment: Affectation proposée (variable -> True/False)
        
        #Returns: (is_valid, stats)
        
        tracemalloc.start()
        start_time = time.time()
        
        for i, clause in enumerate(clauses):
            clause_satisfied = False
            for literal in clause:
                var = abs(literal)
                if var not in assignment:
                    end_time = time.time()
                    current, peak = tracemalloc.get_traced_memory()
                    tracemalloc.stop()
                    return False, {
                        'error': f'Variable {var} not in assignment',
                        'time': end_time - start_time,
                        'memory_peak': peak / 1024
                    }
                
                # Vérifier si le littéral est vrai
                if (literal > 0 and assignment[var]) or (literal < 0 and not assignment[var]):
                    clause_satisfied = True
                    break
            
            if not clause_satisfied:
                end_time = time.time()
                current, peak = tracemalloc.get_traced_memory()
                tracemalloc.stop()
                return False, {
                    'error': f'Clause {i} not satisfied: {clause}',
                    'time': end_time - start_time,
                    'memory_peak': peak / 1024
                }
        
        end_time = time.time()
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        
        return True, {
            'time': end_time - start_time,
            'memory_peak': peak / 1024
        }


def read_dimacs_cnf(filename: str) -> Tuple[List[List[int]], int]:
    #Lit un fichier au format DIMACS CNF
    
    #Format:
    #c commentaire
    #p cnf <num_variables> <num_clauses>
    #<literal1> <literal2> <literal3> 0
    clauses = []
    num_variables = 0
    
    with open(filename, 'r') as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('c'):
                continue
            if line.startswith('p'):
                parts = line.split()
                num_variables = int(parts[2])
                continue
            
            # Lire une clause
            literals = [int(x) for x in line.split() if x != '0']
            if literals:
                clauses.append(literals)
    
    return clauses, num_variables


def generate_random_3sat(num_variables: int, num_clauses: int) -> List[List[int]]:
    #Génère une instance aléatoire de 3-SAT
    
    import random
    clauses = []
    
    for _ in range(num_clauses):
        # Choisir 3 variables distinctes
        vars_chosen = random.sample(range(1, num_variables + 1), 3)
        # Assigner aléatoirement les polarités
        clause = [v * (1 if random.random() > 0.5 else -1) for v in vars_chosen]
        clauses.append(clause)
    
    return clauses

