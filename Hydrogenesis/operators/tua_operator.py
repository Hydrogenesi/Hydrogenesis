from Hydrogenesis.core.atom import Atom


def TUAOperator(atom: Atom) -> Atom:
    return Atom(t=atom.t + 1.0, u=atom.u - 1.0)
