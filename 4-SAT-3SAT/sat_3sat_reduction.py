import time
import tracemalloc
import os
from typing import List, Tuple, Dict

class SATto3SAT:
    def __init__(self):
        self.helper_var_counter = 0
        self.helper_vars = []
        self.original_num_vars = 0
        self.reduction_stats = {}
    
    def parse_instance_file(self, filename: str) -> Tuple[List[List[int]], int]:
        """Parse SAT instance file"""
        clauses = []
        max_var = 0
        
        with open(filename, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith('#'):
                    continue
                
                clause = self._parse_clause(line)
                if clause:
                    clauses.append(clause)
                    max_var = max(max_var, max([abs(lit) for lit in clause]))
        
        return clauses, max_var
    
    def _parse_clause(self, line: str) -> List[int]:
        """Parse single clause: (x1 OU ¬x2 OU x3) -> [1, -2, 3]"""
        line = line.replace('(', '').replace(')', '').strip()
        literals_str = line.split('OU')
        
        clause = []
        for lit_str in literals_str:
            lit_str = lit_str.strip()
            is_negative = '¬' in lit_str
            var_num = lit_str.replace('¬', '').replace('x', '').strip()
            
            if var_num and var_num.isdigit():
                var = int(var_num)
                clause.append(-var if is_negative else var)
        
        return clause
    
    def reduce(self, sat_clauses: List[List[int]], num_vars: int) -> Tuple[List[List[int]], int, Dict]:
        """Convert SAT to 3-SAT with performance measurement"""
        start_time = time.time()
        tracemalloc.start()
        
        self.original_num_vars = num_vars
        self.helper_var_counter = num_vars
        self.helper_vars = []
        
        three_sat_clauses = []
        clause_types = {1: 0, 2: 0, 3: 0, '4+': 0}
        
        for clause in sat_clauses:
            length = len(clause)
            if length <= 3:
                clause_types[length] += 1
            else:
                clause_types['4+'] += 1
            
            three_sat_clauses.extend(self._convert_clause(clause))
        
        end_time = time.time()
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        
        self.reduction_stats = {
            'time_ms': (end_time - start_time) * 1000,
            'memory_kb': peak / 1024,
            'original_vars': self.original_num_vars,
            'helper_vars': len(self.helper_vars),
            'total_vars': self.helper_var_counter,
            'original_clauses': len(sat_clauses),
            'new_clauses': len(three_sat_clauses),
            'clause_types': clause_types,
            'expansion_factor': len(three_sat_clauses) / len(sat_clauses) if sat_clauses else 0
        }
        
        return three_sat_clauses, self.helper_var_counter, self.reduction_stats
    
    def _convert_clause(self, clause: List[int]) -> List[List[int]]:
        """Convert single clause to 3-SAT format"""
        length = len(clause)
        
        if length == 1:
            return [[clause[0], clause[0], clause[0]]]
        elif length == 2:
            return [[clause[0], clause[1], clause[1]]]
        elif length == 3:
            return [clause]
        else:
            return self._split_long_clause(clause)
    
    def _split_long_clause(self, clause: List[int]) -> List[List[int]]:
        """Split clause with 4+ literals using helper variables"""
        result = []
        n = len(clause)
        y_prev = None
        
        for i in range(n - 2):
            if i == 0:
                self.helper_var_counter += 1
                y_new = self.helper_var_counter
                self.helper_vars.append(y_new)
                result.append([clause[0], clause[1], y_new])
                y_prev = y_new
            elif i < n - 3:
                self.helper_var_counter += 1
                y_new = self.helper_var_counter
                self.helper_vars.append(y_new)
                result.append([-y_prev, clause[i + 1], y_new])
                y_prev = y_new
            else:
                result.append([-y_prev, clause[-2], clause[-1]])
        
        return result
    
    def _format_clause(self, clause: List[int]) -> str:
        """Format clause for display: [1, -2, 3] -> (x1 OU ¬x2 OU x3)"""
        literals = [f"x{lit}" if lit > 0 else f"¬x{abs(lit)}" for lit in clause]
        return f"({' OU '.join(literals)})"
    
    def save_3sat_instance(self, three_sat_clauses: List[List[int]], total_vars: int, output_file: str):
        """Save 3-SAT instance to file"""
        # Create output directory if it doesn't exist
        output_dir = os.path.dirname(output_file)
        if output_dir and not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(f"# Instance 3-SAT convertie - {len(three_sat_clauses)} clauses\n")
            f.write(f"# Variables: {total_vars} (dont {len(self.helper_vars)} auxiliaires)\n")
            for clause in three_sat_clauses:
                f.write(f"{self._format_clause(clause)}\n")
            f.write("# Fin de l'instance\n")
    
    def print_stats(self):
        """Print reduction statistics"""
        s = self.reduction_stats
        print(f"\n{'='*60}")
        print(f"STATISTIQUES")
        print(f"{'='*60}")
        print(f"Temps:     {s['time_ms']:.4f} ms")
        print(f"Mémoire:   {s['memory_kb']:.2f} KB")
        print(f"\nVariables: {s['original_vars']} → {s['total_vars']} (+{s['helper_vars']} auxiliaires)")
        print(f"Clauses:   {s['original_clauses']} → {s['new_clauses']} (×{s['expansion_factor']:.2f})")
        print(f"\nRépartition: ", end="")
        types = [(k, v) for k, v in s['clause_types'].items() if v > 0]
        print(", ".join([f"{v}×{k}lit" for k, v in sorted(types, key=lambda x: x[0] if isinstance(x[0], int) else 999)]))
        print(f"{'='*60}")


def validate_reduction(sat_clauses: List[List[int]], three_sat_clauses: List[List[int]], total_vars: int) -> bool:
    """Quick validation of reduction"""
    checks = [
        ("3 littéraux par clause", all(len(c) == 3 for c in three_sat_clauses)),
        ("Pas de clause vide", all(len(c) > 0 for c in three_sat_clauses)),
        ("Variables valides", max([abs(lit) for c in three_sat_clauses for lit in c]) <= total_vars)
    ]
    
    print("\nValidation:")
    all_ok = True
    for name, result in checks:
        print(f"  {'✓' if result else '✗'} {name}")
        all_ok = all_ok and result
    
    return all_ok


def process_instance(input_file: str, output_file: str = None, verbose: bool = True):
    """Process single instance"""
    reducer = SATto3SAT()
    
    if verbose:
        print(f"\n{'='*60}")
        print(f"Fichier: {os.path.basename(input_file)}")
        print(f"{'='*60}")
    
    # Parse
    sat_clauses, num_vars = reducer.parse_instance_file(input_file)
    if verbose:
        print(f"Chargé: {num_vars} variables, {len(sat_clauses)} clauses")
    
    # Reduce
    three_sat_clauses, total_vars, stats = reducer.reduce(sat_clauses, num_vars)
    
    # Show sample clauses
    if verbose:
        print(f"\nExemple SAT → 3-SAT:")
        for i in range(min(3, len(sat_clauses))):
            print(f"  {reducer._format_clause(sat_clauses[i])}")
            print(f"  → {reducer._format_clause(three_sat_clauses[i])}")
    
    # Validate
    if verbose:
        validate_reduction(sat_clauses, three_sat_clauses, total_vars)
        reducer.print_stats()
    
    # Save
    if output_file:
        reducer.save_3sat_instance(three_sat_clauses, total_vars, output_file)
        if verbose:
            print(f"\n✓ Sauvegardé: {os.path.basename(output_file)}")
    
    return stats


def find_sat_files(directory: str = ".") -> List[str]:
    """Find all SAT instance files"""
    files = []
    for root, dirs, filenames in os.walk(directory):
        for filename in filenames:
            if filename.startswith("SAT_") and filename.endswith(".txt"):
                files.append(os.path.join(root, filename))
    return sorted(files)


def run_all_benchmarks(files: List[str]):
    """Run all benchmarks and generate Excel data"""
    print(f"\n{'='*70}")
    print(f"BENCHMARK COMPLET - {len(files)} instances")
    print(f"{'='*70}\n")
    
    results = []
    
    for input_file in files:
        # Generate output file in same directory as input
        directory = os.path.dirname(input_file)
        filename = os.path.basename(input_file).replace("SAT_", "3SAT_")
        output_file = os.path.join(directory, filename)
        
        try:
            stats = process_instance(input_file, output_file, verbose=False)
            results.append({'file': input_file, 'stats': stats})
            print(f"✓ {os.path.basename(input_file)}")
        except Exception as e:
            print(f"✗ {os.path.basename(input_file)}: Erreur - {e}")
    
    # Summary table
    print(f"\n{'='*70}")
    print("RÉSUMÉ DES RÉSULTATS")
    print(f"{'='*70}")
    print(f"{'Instance':<30} {'Vars':<8} {'Clauses':<10} {'Temps(ms)':<12}")
    print(f"{'-'*70}")
    for r in results:
        name = os.path.basename(r['file']).replace('SAT_', '').replace('.txt', '')
        s = r['stats']
        print(f"{name:<30} {s['total_vars']:<8} {s['new_clauses']:<10} {s['time_ms']:<12.4f}")
    
    # stats
    print(f"\n{'='*70}")
    print("STATISTIQUES")
    print(f"{'='*70}")
    print("Instance\t\tVars Orig\tVars Total\tVars Aux\tClauses SAT\tClauses 3SAT\tExpansion\tTemps(ms)\tMémoire(KB)")
    for r in results:
        name = os.path.basename(r['file']).replace('SAT_', '').replace('.txt', '')
        s = r['stats']
        print(f"{name}\t{s['original_vars']}\t\t{s['total_vars']}\t\t{s['helper_vars']}\t\t"
              f"{s['original_clauses']}\t\t{s['new_clauses']}\t\t{s['expansion_factor']:.2f}\t\t"
              f"{s['time_ms']:.4f}\t\t{s['memory_kb']:.2f}")
    
    print(f"\n{'='*70}")
    print(f"✓ {len(results)} instances traitées avec succès!")
    print(f"{'='*70}")


def main_menu():
    print(f"\n{'='*70}")
    print("SAT → 3-SAT REDUCTION")
    print(f"{'='*70}")
    
    # Find available files
    files = find_sat_files()
    
    if not files:
        print("\n❌ Aucun fichier SAT trouvé!")
        print("Assurez-vous que les fichiers SAT_*.txt sont dans le dossier.")
        return
    
    print(f"\nFichiers trouvés: {len(files)}")
    for i, f in enumerate(files, 1):
        print(f"  {i}. {os.path.basename(f)}")
    
    print(f"\nOptions:")
    print(f"  [1-{len(files)}] - Tester une instance spécifique")
    print(f"  [A] - Tester TOUTES les instances")
    print(f"  [Q] - Quitter")
    
    while True:
        choice = input(f"\nVotre choix: ").strip().upper()
        
        if choice == 'Q':
            print("Au revoir!")
            break
        
        elif choice == 'A':
            run_all_benchmarks(files)
            break
        
        elif choice.isdigit() and 1 <= int(choice) <= len(files):
            idx = int(choice) - 1
            input_file = files[idx]
            
            # Generate output file in same directory as input
            directory = os.path.dirname(input_file)
            filename = os.path.basename(input_file).replace("SAT_", "3SAT_")
            output_file = os.path.join(directory, filename)
            
            process_instance(input_file, output_file, verbose=True)
            
            # Ask if continue
            cont = input("\nTester une autre instance? (O/N): ").strip().upper()
            if cont != 'O':
                break
        
        else:
            print(f"❌ Choix invalide! Entrez un nombre entre 1 et {len(files)}, A, ou Q")


if __name__ == "__main__":
    main_menu()