import unittest
from two_sum import two_sum

class TestTwoSum(unittest.TestCase):
    def test_example_1(self):
        # Caso clássico em que a soma do alvo é gerada pelos primeiros números
        self.assertEqual(two_sum([2, 7, 11, 15], 9), [0, 1])

    def test_example_2(self):
        # Array pequeno e não sequencial
        self.assertEqual(two_sum([3, 2, 4], 6), [1, 2])

    def test_example_3(self):
        # Elementos idênticos no array que geram o alvo
        self.assertEqual(two_sum([3, 3], 6), [0, 1])
        
    def test_no_solution(self):
        # Não existe soma para o número passado, a função retornará None
        self.assertIsNone(two_sum([1, 2, 3], 7))
        
    def test_negative_numbers(self):
        # Testando inteiros negativos e positivos variados
        self.assertEqual(two_sum([-1, -2, -3, -4, -5], -8), [2, 4])
        self.assertEqual(two_sum([-1, 4, 6, 8, -5], 3), [0, 1])
        
    def test_large_array(self):
        # Validando performance com alvos não adjacentes / array grande
        self.assertEqual(two_sum([i for i in range(100)] + [100, 101], 201), [100, 101])

if __name__ == '__main__':
    unittest.main()
