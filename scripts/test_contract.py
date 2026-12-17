from pathlib import Path
import unittest

class RepositoryContract(unittest.TestCase):
    def test_dataset_generators_exist(self):
        for name in ('nepal-ph', 'sabah-knowlesi', 'malawi-img', 'pdf-extract', 'trap-items'):
            self.assertTrue((Path('datasets') / name / 'generate.py').is_file(), name)

if __name__ == '__main__':
    unittest.main()
