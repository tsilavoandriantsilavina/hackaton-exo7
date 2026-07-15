"""
Module pour interpréter et encoder des messages en Brainfuck.
"""

def precompute_jumps(code: str) -> dict[int, int]:
    """
    Pré-calcule les destinations des sauts pour les boucles [ et ].
    Renvoie un dictionnaire associant l'indice d'une boucle ouvrante/fermante
    à son homologue.
    """
    stack = []
    jumps = {}
    for i, char in enumerate(code):
        if char == '[':
            stack.append(i)
        elif char == ']':
            if not stack:
                raise ValueError(f"Parenthésage incorrect : ']' en trop à l'indice {i}")
            start = stack.pop()
            jumps[start] = i
            jumps[i] = start
    if stack:
        raise ValueError(f"Parenthésage incorrect : '[' non fermée à l'indice {stack[-1]}")
    return jumps

def run_brainfuck(code: str, input_data: str = "") -> str:
    """
    Interprète le code Brainfuck donné et retourne sa sortie textuelle.
    
    Args:
        code: Le code source Brainfuck.
        input_data: Données d'entrée pour l'instruction ','.
        
    Returns:
        La chaîne de caractères produite par le programme.
    """
    # Filtrer pour ne garder que les instructions Brainfuck valides
    clean_code = "".join(c for c in code if c in "><+-.,[]")
    
    try:
        jumps = precompute_jumps(clean_code)
    except ValueError as e:
        return f"Erreur : {e}"
        
    tape = [0] * 30000
    ptr = 0
    ip = 0
    input_ptr = 0
    output = []
    
    while ip < len(clean_code):
        cmd = clean_code[ip]
        
        if cmd == '>':
            ptr = (ptr + 1) % len(tape)
        elif cmd == '<':
            ptr = (ptr - 1) % len(tape)
        elif cmd == '+':
            tape[ptr] = (tape[ptr] + 1) & 0xFF
        elif cmd == '-':
            tape[ptr] = (tape[ptr] - 1) & 0xFF
        elif cmd == '.':
            output.append(chr(tape[ptr]))
        elif cmd == ',':
            if input_ptr < len(input_data):
                tape[ptr] = ord(input_data[input_ptr]) & 0xFF
                input_ptr += 1
            else:
                tape[ptr] = 0  # Comportement standard en cas de fin d'entrée
        elif cmd == '[':
            if tape[ptr] == 0:
                ip = jumps[ip]
        elif cmd == ']':
            if tape[ptr] != 0:
                ip = jumps[ip]
                
        ip += 1
        
    return "".join(output)

def _get_best_transition(diff: int) -> str:
    """
    Génère la séquence d'instructions Brainfuck la plus courte pour appliquer la
    différence `diff` sur la cellule courante en utilisant un seul registre auxiliaire
    (la cellule suivante, qui doit être propre/à 0 avant et après).
    """
    if diff == 0:
        return ""
        
    abs_diff = abs(diff)
    sign_char = '+' if diff > 0 else '-'
    
    # Représentation directe sans boucle (ex: +++ ou ---)
    best_code = sign_char * abs_diff
    best_len = abs_diff
    
    # Recherche d'une boucle optimale du type : > a+ [ < b(sign_char) > - ] < rem
    # Avec a * b proche de abs_diff
    for a in range(1, 21):
        for b in range(1, 21):
            prod = a * b
            remainder = abs_diff - prod
            
            # Code de la boucle :
            # > (move to helper)
            # + * a (set loop counter)
            # [ < (loop start, move to main cell)
            # sign_char * b (add/sub b)
            # > - ] (move to helper, decrement, loop end)
            # < (move back to main cell)
            loop_part = f">{'+'*a}[<{sign_char*b}>-]<"
            
            # Ajustement du reste
            if remainder > 0:
                rem_code = sign_char * remainder
            elif remainder < 0:
                # Si on a dépassé, on applique le signe opposé
                opposite_sign = '-' if diff > 0 else '+'
                rem_code = opposite_sign * abs(remainder)
            else:
                rem_code = ""
                
            candidate_code = loop_part + rem_code
            if len(candidate_code) < best_len:
                best_code = candidate_code
                best_len = len(candidate_code)
                
    return best_code

def encode_to_brainfuck(message: str) -> str:
    """
    Encode un message texte sous forme de programme Brainfuck qui,
    lorsqu'il est exécuté, affiche ce message.
    
    Utilise une optimisation par boucle pour minimiser la taille du code généré.
    """
    current_val = 0
    code_parts = []
    
    for char in message:
        target_val = ord(char)
        diff = target_val - current_val
        
        transition = _get_best_transition(diff)
        code_parts.append(transition + ".")
        
        current_val = target_val
        
    return "".join(code_parts)
