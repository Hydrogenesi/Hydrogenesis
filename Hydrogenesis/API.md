# Hydrogenesis API Reference
Unified Atom — T · U · A

This API reference documents the callable interfaces for Hydrogenesis modules.

---

## Core Modules

### `tension.py`
```python
Tension(value: float) -> float
```
Applies radial constraint to atomic geometry.

### `unity.py`
```python
Unity(field: Field) -> Field
```
Binds field cohesion.

### `atom.py`
```python
Atom(t: float, u: float) -> AtomState
```
Constructs the atomic nucleus.

## Operators

### `tua_operator.py`
```python
TUAOperator(atom: AtomState) -> AtomState
```
Contracts Σ, stabilizes Φ, modulates Ω.

### `tua_fieldmap.py`
```python
FieldMap(atom: AtomState) -> FieldGeometry
```
Generates atomic field geometry.

## Stabilizers

### `tua_stabilizer.py`
```python
Stabilizer(atom: AtomState) -> AtomState
```
Maintains resonance and contraction.

## Invariants

### `tua_invariant.json`
Defines:
- Σ structural invariant
- Φ field invariant
- Ω angular invariant

## Integration Points
### QPE Binding
Hydrogenesis integrates into QPE via:

```python
from Hydrogenesis.core.atom import Atom
from Hydrogenesis.operators.tua_operator import TUAOperator
```

### Codex Binding
Codex plates reference Hydrogenesis invariants.
