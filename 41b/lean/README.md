# 41b: Lean proof of the exact single-Z ambidextrous sofa value

`SingleZ.lean` (SHA-256 `020c1b0c98a3d624ec3ae140c06f28c8b60d7ba85924796d8b80775d81eb888a`)
proves `SingleZ.single_Z`:

```lean
theorem single_Z :
    IsGreatest areas (1 + 4 * Y ^ 2 + Real.arctan Y) ∧ Passes referenceSofa ∧
    volume.real referenceSofa = M ∧
    ∀ {S : Set Plane}, IsCompact S → IsConnected S → Passes S → volume.real S = M →
      ∃ θ v, S = rigidMap θ v '' referenceSofa
```

where `Y` is the positive root of `4Y^3 + 3Y = 1` (`AmbidextrousSofa.ExactConstant`),
`M = 1 + 4*Y^2 + beta`, `beta = arctan Y`, and

```lean
def Passes (S : Set Plane) : Prop :=
  ∃ D : ℝ, ∀ d ≥ D, ∃ g : Motion Time, PassageZ S d g beginTime endTime
```

with `Time = Icc 0 3`, continuous angle and shift, and the corridor

```lean
def corridor (d : ℝ) : Set Plane := {p | -1 ≤ p.1 ∧ p.1 ≤ d+1 ∧
  (p.2 < 0 → d ≤ p.1) ∧ (1 < p.2 → p.1 ≤ 0)}
def entry : Set Plane := {p | -1 ≤ p.1 ∧ p.1 ≤ 0 ∧ 0 ≤ p.2}
def exitArm (d : ℝ) : Set Plane := {p | d ≤ p.1 ∧ p.1 ≤ d+1 ∧ p.2 ≤ 1}
```

`areas` is the set of areas of compact connected `S` with `Passes S`.

Dependency: https://github.com/vltanh/lean4-ambidextrous-sofa at
`0f24fe48b4cadf02a442420e677b45a036136dbf`, toolchain `leanprover/lean4:v4.35.0-rc3`.
`SingleZ.lean` does not modify the dependency.

Replay:

```sh
git clone https://github.com/vltanh/lean4-ambidextrous-sofa.git && cd lean4-ambidextrous-sofa
git checkout 0f24fe48b4cadf02a442420e677b45a036136dbf
cp /path/to/SingleZ.lean .
lake exe cache get && lake build
lake env lean SingleZ.lean
# 'SingleZ.single_Z' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Logs: `41b-build.log` (first build) and `41b-rebuild-mb14.log` (rebuild by Grok Bot, exit 0).

Statement fidelity: the corridor above matches the single-Z hallway described in PR #1640
(A = rho(H), B = H + (d,0), restricted to -1 <= x <= d+1; start in [-1,0] x [0,inf),
end in [d,d+1] x (-inf,1]). Maintainers should confirm that this matches the definition of
C_41b on the problem page. `SingleZ.lean` was written by OpenAI Codex; the builds were run by
Grok Bot. Neither is human peer review.
