"""
Module ASCII Art.

Ce module fournit deux fonctions pour encoder une chaîne de caractères
en une liste de tuples (caractère, occurrences consécutives) :
- artcode_i : version itérative
- artcode_r : version récursive

Exemples :
    >>> artcode_i("MMMMaaacXolloMM")
    [('M', 4), ('a', 3), ('c', 1), ('X', 1), ('o', 1), ('l', 2), ('o', 1), ('M', 2)]

    >>> artcode_r("MMMMaaacXolloMM")
    [('M', 4), ('a', 3), ('c', 1), ('X', 1), ('o', 1), ('l', 2), ('o', 1), ('M', 2)]
"""

import sys

# Mandatory for the recursive solution to work on large inputs
sys.setrecursionlimit(2000)


def artcode_i(s: str) -> list[tuple[str, int]]:
    """Encode une chaîne en liste de tuples (itératif).

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list[tuple[str, int]]: la liste des tuples (caractère, occurrences)

    Exemples:
        >>> artcode_i("aaabbc")
        [('a', 3), ('b', 2), ('c', 1)]
        >>> artcode_i("")
        []
    """
    if not s:
        return []

    chars = [s[0]]
    occs = [1]

    for i in range(1, len(s)):
        if s[i] == s[i - 1]:
            occs[-1] += 1
        else:
            chars.append(s[i])
            occs.append(1)

    return list(zip(chars, occs))


def artcode_r(s: str) -> list[tuple[str, int]]:
    """Encode une chaîne en liste de tuples (récursif).

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list[tuple[str, int]]: la liste des tuples (caractère, occurrences)

    Exemples:
        >>> artcode_r("aaabbc")
        [('a', 3), ('b', 2), ('c', 1)]
        >>> artcode_r("")
        []
    """
    if not s:
        return []

    i = 1
    while i < len(s) and s[i] == s[0]:
        i += 1

    return [(s[0], i)] + artcode_r(s[i:])


def main() -> None:
    """Point d'entrée principal : affiche des exemples d'encodage."""
    example = "MMMMaaacXolloMM"
    print("Itératif :", artcode_i(example))
    print("Récursif :", artcode_r(example))


if __name__ == "__main__":
    main()
