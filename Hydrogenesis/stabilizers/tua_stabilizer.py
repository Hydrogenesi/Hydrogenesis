from Hydrogenesis.core.atom import Atom


def Stabilizer(atom: Atom) -> Atom:
    return Atom(t=atom.t, u=atom.u)
