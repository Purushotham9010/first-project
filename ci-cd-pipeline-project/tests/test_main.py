import unittest
from ci_cd_pipeline_project.src.main import main

class TestMain(unittest.TestCase):
    def test_main(self):
        self.assertEqual(main(), None)

if __name__ == '__main__':
    unittest.main()