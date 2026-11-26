import unittest
from unittest.mock import mock_open, patch
from read_lines import read_lines


class TestLector(unittest.TestCase):
    # Simula y verifica lineas esperadas
    def test_read_lines_success(self):
        fake_contect = "MODO=PRODUCCION\nPUERTO=8080"
        m_open = mock_open(read_data = fake_contect)
        with patch("builtins.open", m_open):
            result = read_lines("ruta/falsa/config.txt")
        self.assertEqual(result, ["MODO=PRODUCCION\n", "PUERTO=8080"])
        m_open.assert_called_once_with(
            "ruta/falsa/config.txt", "r"
        )
    # File Error
    def test_read_lines_file_not_found(self):
        with patch("builtins.open", side_effect = FileNotFoundError):
            with self.assertRaises(FileNotFoundError):
                read_lines("ruta/que/no_existe.txt")

if __name__ == "__main__":
    unittest.main()
