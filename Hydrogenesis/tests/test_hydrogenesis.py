import unittest

from Hydrogenesis.core.atom import Atom
from Hydrogenesis.operators.tua_operator import TUAOperator
from Hydrogenesis.stabilizers.tua_stabilizer import Stabilizer


class TestHydrogenesis(unittest.TestCase):
    def test_atom_creation(self):
        atom = Atom(t=1.0, u=1.0)
        self.assertEqual(atom.t, 1.0)
        self.assertEqual(atom.u, 1.0)

    def test_tua_operator_changes_state(self):
        atom = Atom(t=1.0, u=1.0)
        new_atom = TUAOperator(atom)
        self.assertNotEqual((atom.t, atom.u), (new_atom.t, new_atom.u))

    def test_stabilizer_returns_atom(self):
        atom = Atom(t=1.0, u=1.0)
        stabilized = Stabilizer(atom)
        self.assertIsNotNone(stabilized)


if __name__ == "__main__":
    unittest.main()
