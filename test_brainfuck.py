import unittest
from brainfuck import run_brainfuck, encode_to_brainfuck

class TestBrainfuckInterpreter(unittest.TestCase):
    def test_simple_output(self):
        # Affiche le caractère A (ASCII 65)
        # 65 = 10 * 6 + 5
        code = "++++++++++[>++++++<-]>+++++."
        self.assertEqual(run_brainfuck(code), "A")

    def test_hello_world(self):
        # Hello World standard en Brainfuck
        code = "++++++++[>++++[>++>+++>+++>+<<<<-]>+>+>->>+[<]<-]>>.>---.+++++++..+++.>>.<-.<.+++.------.--------.>>+.>++."
        self.assertEqual(run_brainfuck(code), "Hello World!\n")

    def test_input_handling(self):
        # Lit 3 caractères de l'entrée et les affiche dans l'ordre inverse
        code = ",>,>,.<.<."
        self.assertEqual(run_brainfuck(code, input_data="XYZ"), "ZYX")

    def test_input_eof(self):
        # Demande une entrée mais pas assez de données : retourne 0 (comportement standard)
        code = ",."
        self.assertEqual(run_brainfuck(code, input_data=""), chr(0))

    def test_nested_loops(self):
        # Boucles imbriquées simples pour multiplication
        # Cellule 0 = 3
        # Cellule 1 = 4
        # Cellule 2 = 3 * 4 = 12
        # Affiche le caractère avec ASCII 12 + 48 = 60 ('<')
        code = "+++[>++++[>>+<<-]<-]>>>++++++++++++++++++++++++++++++++++++++++++++++++."
        self.assertEqual(run_brainfuck(code), "<")

    def test_invalid_brackets_unclosed(self):
        code = "++[>++<-"
        self.assertTrue(run_brainfuck(code).startswith("Erreur : Parenthésage incorrect"))

    def test_invalid_brackets_extra_close(self):
        code = "++[>++<-]]"
        self.assertTrue(run_brainfuck(code).startswith("Erreur : Parenthésage incorrect"))

class TestBrainfuckEncoder(unittest.TestCase):
    def test_encode_empty(self):
        self.assertEqual(encode_to_brainfuck(""), "")

    def test_encode_decode_roundtrip(self):
        messages = [
            "A",
            "Hello",
            "Brainfuck is fun!",
            "1234567890",
            "Hello, World!\n"
        ]
        for msg in messages:
            bf_code = encode_to_brainfuck(msg)
            decoded = run_brainfuck(bf_code)
            self.assertEqual(decoded, msg, f"Échec de l'encodage/décodage pour le message : {repr(msg)}")

    def test_encoder_efficiency(self):
        # Vérifions que le code généré pour 'A' (ASCII 65) est plus court que 65 caractères de '+'
        bf_code = encode_to_brainfuck("A")
        # 'A' direct serait 65 pluses + 1 point = 66
        self.assertLess(len(bf_code), 66)

if __name__ == "__main__":
    unittest.main()
