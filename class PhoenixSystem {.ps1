class PhoenixSystem {
    [double]$Curvature = 0.0
    [double]$ReferenceCurvature = 1.0

    [double]$AngularMomentum = 0.0
    [double]$Mass = 0.0
    [double]$Radius = 0.0

    [double]$ShellRadius = 0.0
    [double]$NucleusRadius = 0.0

    [double]$CoreDensity = 1.0
    [double]$ShellDensity = 1.0

    [double]$FieldPotentialInner = 0.0
    [double]$FieldPotentialOuter = 0.0
    [double]$FieldRadiusInner = 0.0
    [double]$FieldRadiusOuter = 0.0

    [double]$InnerTorusRadius = 0.0
    [double]$MiddleTorusRadius = 0.0
    [double]$OuterTorusRadius = 0.0

    [double]$InnerTorusResonance = 0.0
    [double]$MiddleTorusResonance = 0.0
    [double]$OuterTorusResonance = 0.0

    [double]$TriTorusInterference = 0.0
    [double]$ResonanceDamping = 0.0

    [double]$FlameEquilibrium = 0.0
    [double]$CoilEquilibrium = 0.0

    [double[]]$OmegaHistory
    [double[]]$SigmaHistory
    [double[]]$PhiHistory

    [string]$LastCodexPath
    [string]$LastCodexStamp

    [double]$DeltaOmega = 0.0
    [double]$DeltaSigma = 0.0
    [double]$DeltaPhi = 0.0

    [double]$ContractedOmega = 0.0
    [double]$ContractedSigma = 0.0
    [double]$ContractedPhi = 0.0

    # v5: harmonic decay + attractor basin
    [double]$HarmonicDecayRate = 0.02
    [double]$AttractorOmega     = 1.0
    [double]$AttractorSigma     = 0.0
    [double]$AttractorPhi       = 1.0

    PhoenixSystem() {
        $this.OmegaHistory = @()
        $this.SigmaHistory = @()
        $this.PhiHistory   = @()
    }
}
