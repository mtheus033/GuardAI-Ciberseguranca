import unittest
from guardai.scanner import scan_source

class TestesDoAnalisador(unittest.TestCase):
    def test_identifica_eval(self):
        self.assertIn("G002", {a.rule_id for a in scan_source("resultado = eval(entrada)\n")})
    def test_identifica_shell_true(self):
        codigo = "import subprocess\nsubprocess.run(comando, shell=True)\n"
        self.assertIn("G003", {a.rule_id for a in scan_source(codigo)})
    def test_identifica_credencial(self):
        self.assertIn("G004", {a.rule_id for a in scan_source('api_token = "exemplo"\n')})
    def test_consulta_parametrizada(self):
        codigo = 'cursor.execute("SELECT * FROM usuarios WHERE id = ?", (id_usuario,))\n'
        self.assertNotIn("G001", {a.rule_id for a in scan_source(codigo)})
    def test_erro_de_sintaxe(self):
        self.assertEqual(scan_source("def quebrada(:\n")[0].rule_id, "G000")

if __name__ == "__main__":
    unittest.main()
