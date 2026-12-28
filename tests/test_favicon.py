import unittest,sys,os
sys.path.insert(0,os.path.dirname(os.path.dirname(__file__)))
from favicon import make_svg
class T(unittest.TestCase):
 def test_svg(self):self.assertIn('>AT<',make_svg('AT'))
if __name__=='__main__':unittest.main()
