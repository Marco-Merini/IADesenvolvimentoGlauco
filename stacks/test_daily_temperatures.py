import unittest
from daily_temperatures import daily_temperatures

class TestDailyTemperatures(unittest.TestCase):
    def test_example_1(self):
        res = daily_temperatures([73,74,75,71,69,72,76,73])
        self.assertEqual(res, [1,1,4,2,1,1,0,0])

    def test_example_2(self):
        res = daily_temperatures([30,40,50,60])
        self.assertEqual(res, [1,1,1,0])

    def test_example_3(self):
        res = daily_temperatures([30,60,90])
        self.assertEqual(res, [1,1,0])

    def test_all_decreasing(self):
        res = daily_temperatures([90,80,70])
        self.assertEqual(res, [0,0,0])

if __name__ == '__main__':
    unittest.main()
