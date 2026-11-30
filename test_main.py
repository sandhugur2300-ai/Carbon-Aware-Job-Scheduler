import unittest
from main import schedule
class Tests(unittest.TestCase):
 def test_lowest(self):self.assertEqual(schedule([9,2,5],[{'name':'x','duration':1}])[0]['start_hour'],1)
if __name__=='__main__':unittest.main()
