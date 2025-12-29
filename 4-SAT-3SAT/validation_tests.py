from sat_3sat_reduction import SATto3SAT

def test_case(name: str, sat_clauses, expected_clauses_count, expected_helpers):
    """Test single case"""
    print(f"\n{'='*60}")
    print(f"TEST: {name}")
    print(f"{'='*60}")
    
    reducer = SATto3SAT()
    num_vars = max([abs(lit) for c in sat_clauses for lit in c])
    
    print(f"SAT: {sat_clauses}")
    
    three_sat, total_vars, stats = reducer.reduce(sat_clauses, num_vars)
    
    print(f"3-SAT: {three_sat}")
    print(f"Variables auxiliaires: {len(reducer.helper_vars)}")
    
    # Check
    ok1 = len(three_sat) == expected_clauses_count
    ok2 = len(reducer.helper_vars) == expected_helpers
    ok3 = all(len(c) == 3 for c in three_sat)
    
    success = ok1 and ok2 and ok3
    
    print(f"\nRésultats:")
    print(f"  {'✓' if ok1 else '✗'} Nombre de clauses: {len(three_sat)} (attendu: {expected_clauses_count})")
    print(f"  {'✓' if ok2 else '✗'} Variables aux: {len(reducer.helper_vars)} (attendu: {expected_helpers})")
    print(f"  {'✓' if ok3 else '✗'} Toutes 3 littéraux: {ok3}")
    
    print(f"\n{'✓ RÉUSSI' if success else '✗ ÉCHOUÉ'}")
    return success


def run_all_tests():
    """Run all validation tests"""
    print(f"\n{'='*70}")
    print("TESTS DE VALIDATION")
    print(f"{'='*70}")
    
    tests = [
        # (name, sat_clauses, expected_3sat_count, expected_helpers)
        ("1 littéral", [[1], [2]], 2, 0),
        ("2 littéraux", [[1, -2], [3, 4]], 2, 0),
        ("3 littéraux", [[1, -2, 3]], 1, 0),
        ("4 littéraux", [[1, 2, 3, 4]], 2, 1),
        ("5 littéraux", [[1, 2, 3, 4, 5]], 3, 2),
        ("7 littéraux", [[1, 2, 3, 4, 5, 6, 7]], 5, 4),
        ("Mixte", [[1], [2, 3], [4, 5, 6], [7, 8, 9, 10]], 5, 1),
    ]
    
    results = []
    for test_data in tests:
        results.append(test_case(*test_data))
    
    # Summary
    print(f"\n{'='*70}")
    print("RÉSUMÉ")
    print(f"{'='*70}")
    print(f"Tests réussis: {sum(results)}/{len(results)}")
    
    if all(results):
        print("\n✓ TOUS LES TESTS RÉUSSIS!")
        print("Votre implémentation est correcte.")
    else:
        print(f"\n✗ {len(results) - sum(results)} test(s) échoué(s)")
    
    return all(results)


if __name__ == "__main__":
    success = run_all_tests()
    
    if success:
        print("\n" + "="*70)
        print("Vous pouvez maintenant utiliser:")
        print("  python sat_3sat_reduction.py")
        print("pour traiter vos instances!")
        print("="*70)