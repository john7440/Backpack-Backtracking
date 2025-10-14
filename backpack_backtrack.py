#!/usr/bin/env python
# -*- coding: utf-8 -*-


import random

# On génère des objets aléatoires
def generate_items(n, max_weight=50, max_value=100):
    """
    Generates a list of n items randomly.

    :param n: number of items.
    :param max_weight: maximum weight of items.
    :param max_value: maximum value of items.
    :return: two lists of n items containing weights and values.
    """
    weights = [random.randint(1, max_weight) for _ in range(n)]
    values = [random.randint(1, max_value) for _ in range(n)]
    return weights, values

# Backtracking
def backpack_backtrack(weights, values, capacity, index=0):
    """
    Resolve the backpack problem using backtracking.

    :param weights: list of weights of items.
    :param values: list of values of items.
    :param capacity: maximum capacity of backpack.
    :param index: current index of items list.
    :return: maximal value the backpack can take.
    """
    # Condition d'arrêt de la récursion, à la fin da la liste 'weights', car il
    # n'y a plus rien à ajouter
    if index == len(weights):
        result = 0

    # Cas où l'objet actuel est trop lourd, on ignore donc cet objet
    # et on passe au suivant
    elif weights[index] > capacity:
        result = backpack_backtrack(weights, values, capacity, index + 1)

    # Cas où l'objet peut être pris :
    else:
        # Deux choix : 1. Ne pas prendre l'objet → appel récursif sans le prendre
        #              2. Prendre l'objet → on ajoute sa valeur et ont appel récursivement
        #                                   avec une capacité du sac réduite.
        without_item = backpack_backtrack(weights, values, capacity, index + 1)
        with_item = values[index] + backpack_backtrack(weights, values, capacity - weights[index], index + 1)
        result = max(without_item, with_item)

    return result

def tests():
    """
    This function tests the backpack problem with multiple case.

    :return: print out items generated, maximum capacity of the backpack and
    the maximal value the backpack can take.
    """
    print("=== Tests du problème du sac à dos ===\n")

    for test_num in range(1,4):
        n = random.randint(4, 8)  # nombre d'objets
        capacity = random.randint(30, 100)  # capacité du sac
        weights, values = generate_items(n) # appel de notre fonction generate_items()
        print(f"Objets générés :")
        for i in range(n):
            print(f"  Objet {i + 1}: poids = {weights[i]}, valeur = {values[i]}")
        print(f"Capacité du sac : {capacity}")
        max_value = backpack_backtrack(weights, values, capacity) # calcul de la valeur maximale possible avec notre fonction
        print(f"Valeur maximale obtenue : {max_value}\n")


def main():
    """
    This is the main function.
    It calls the tests() function.

    :return: multiples result of tests
    """
    tests()

if __name__ == '__main__':
    main()