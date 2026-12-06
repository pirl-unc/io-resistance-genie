"""Pydantic models for the living literature synthesis pipeline.

These are the shared ground-truth schemas used by every stage (fetch, triage,
extract, synthesize) and are the contract the Option-3 API pipeline would
honor unchanged.
"""

from __future__ import annotations

from datetime import date, datetime
from enum import Enum

from pydantic import BaseModel, Field


class Source(str, Enum):
    PUBMED = "pubmed"
    BIORXIV = "biorxiv"
    MEDRXIV = "medrxiv"
    OTHER_PREPRINT = "other_preprint"


class MechanismClass(str, Enum):
    ANTIGEN_PRESENTATION = "antigen_presentation"
    IFN_GAMMA_SIGNALING = "ifn_gamma_signaling"
    TME_EXCLUSION = "tme_exclusion"
    TUMOR_INTRINSIC_SIGNALING = "tumor_intrinsic_signaling"
    T_CELL_EXHAUSTION = "t_cell_exhaustion"
    METABOLIC = "metabolic"
    MICROBIOME = "microbiome"
    CLINICAL_INTERVENTION = "clinical_intervention"
    OTHER = "other"


class ModelSystem(str, Enum):
    CELL_LINE = "cell_line"
    MOUSE = "mouse"
    PATIENT_COHORT = "patient_cohort"
    CLINICAL_TRIAL = "clinical_trial"
    META_ANALYSIS = "meta_analysis"
    REVIEW = "review"


class Species(str, Enum):
    """Species origin of the supporting evidence for a claim.

    Orthogonal to `ModelSystem`: a single claim can carry multiple labels when
    its `supporting_paper_ids` span multiple model systems. `in_vitro` is a
    methodology flag, not a species — it co-occurs with `human` or `mouse`
    whenever supporting evidence is cell-line / primary-cell / organoid work.
    """
    HUMAN = "human"
    MOUSE = "mouse"
    OTHER_ANIMAL = "other_animal"
    IN_VITRO = "in_vitro"


class ConfidenceLevel(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class FindingCategory(str, Enum):
    CONFIRMS = "confirms"
    REFINES = "refines"
    CHALLENGES = "challenges"
    NOVEL = "novel"


class EvidenceTier(str, Enum):
    """How settled a claim is across the field as a whole.

    Distinct from per-paper `ConfidenceLevel`, which rates a single study's
    internal evidence. A single high-confidence paper does not make a claim
    `established` — established requires durable, multi-group replication.
    """
    ESTABLISHED = "established"          # durable consensus; replicated across groups; often clinically validated
    SUSPECTED = "suspected"              # mechanistically appealing; limited or preclinical-only support
    CONTRADICTORY = "contradictory"      # field has genuinely conflicting findings; prior consensus weakened
    EMERGING = "emerging"                # recent finding, plausible, not yet settled


class Paper(BaseModel):
    """Canonical record for a single paper. Append-only to data/papers.jsonl."""

    id: str
    pmid: str | None = None
    pmcid: str | None = None
    doi: str | None = None
    title: str
    authors: list[str] = Field(default_factory=list)
    journal: str | None = None
    pub_date: date | None = None
    abstract: str | None = None
    source: Source
    url: str | None = None
    is_open_access: bool = False
    ingest_date: date


class Confidence(BaseModel):
    level: ConfidenceLevel
    reasoning: str


class HumanStudyData(BaseModel):
    """Structured, table-ready fields for a human study.

    Required (non-null) only when `PaperExtraction.model_system` is in
    {patient_cohort, clinical_trial, meta_analysis}. `feature` is the only
    non-optional field; every other value is allowed to be null and renders
    as "—" in the generated evidence tables.
    """

    n_patients: int | None = None              # single integer for the 'N' column
    n_description: str | None = None           # when n_patients alone misleads (e.g. pooled cohorts)
    feature: str                               # what is associated with response / OS / PFS
    effect_type: str | None = None             # "HR" | "OR" | "ORR" | "PFS" | "OS" | "DFS" | "RR" | ...
    effect_value: str | None = None            # point estimate as string: "0.50" | "52%" | "86.3% vs 76.2%"
    effect_ci_or_p: str | None = None          # "95% CI 0.02–0.39" or "p<0.001"
    method: str | None = None                  # "WES" | "IHC" | "ctDNA" | "scRNA-seq" | "LOHHLA" | ...


class PaperExtraction(BaseModel):
    """Structured extraction from a single kept paper. Append-only to data/extractions.jsonl."""

    paper_id: str
    mechanism_class: MechanismClass
    model_system: ModelSystem
    key_finding: str
    intervention: str | None = None
    outcome: str | None = None
    effect_size: str | None = None
    confidence: Confidence
    caveats: list[str] = Field(default_factory=list)
    surprising_why: str | None = None
    extraction_date: date
    human_study: HumanStudyData | None = None


class TriageDecision(BaseModel):
    """Per-paper triage output. Written to run/triage.jsonl each run."""

    paper_id: str
    keep: bool
    relevance: int = Field(ge=0, le=5)
    novelty_guess: int = Field(ge=0, le=5)
    categories: list[MechanismClass] = Field(default_factory=list)
    reason: str


class ClaimInState(BaseModel):
    text: str
    mechanism_class: MechanismClass
    confidence: ConfidenceLevel
    evidence_tier: EvidenceTier = EvidenceTier.EMERGING
    species: list[Species] = Field(default_factory=list)
    supporting_paper_ids: list[str]


class KnowledgeState(BaseModel):
    """Compressed representation of the current synthesis. data/knowledge_state.json."""

    last_run: datetime
    synthesis_summary: str
    top_claims: list[ClaimInState] = Field(default_factory=list)
    mechanism_summaries: dict[str, str] = Field(default_factory=dict)
    version: int = 1
