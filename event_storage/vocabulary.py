from pathlib import Path
from typing import Any

from pydantic import BaseModel, ConfigDict, Field


class NamedVocabularyEntry(BaseModel):
    """Vocabulary entry for reference tables keyed by name."""

    model_config = ConfigDict(extra="forbid")

    name: str
    description: str | None = None


class CriticalityVocabularyEntry(BaseModel):
    """Vocabulary entry for Criticality, which is keyed by level."""

    model_config = ConfigDict(extra="forbid")

    level: str
    description: str | None = None


class MethodVocabularyEntry(BaseModel):
    """Vocabulary entry for Method, which carries method-specific fields."""

    model_config = ConfigDict(extra="forbid")

    name: str
    is_manual: bool = False
    description: str | None = None
    configuration: dict[str, Any] | None = None


class VocabularyConfig(BaseModel):
    """Reference vocabulary used to initialize lookup tables."""

    model_config = ConfigDict(extra="forbid")

    annotation_types: list[NamedVocabularyEntry] = Field(default_factory=list)
    metadata_types: list[NamedVocabularyEntry] = Field(default_factory=list)
    criticalities: list[CriticalityVocabularyEntry] = Field(default_factory=list)
    categories: list[NamedVocabularyEntry] = Field(default_factory=list)
    methods: list[MethodVocabularyEntry] = Field(default_factory=list)
    statuses: list[NamedVocabularyEntry] = Field(default_factory=list)

    @classmethod
    def from_json(cls, path: str | Path) -> "VocabularyConfig":
        """Load vocabulary config from a JSON file."""
        return cls.model_validate_json(Path(path).read_text())


# Default vocabulary configuration
DEFAULT_VOCABULARY = VocabularyConfig(
    annotation_types=[
        NamedVocabularyEntry(
            name="2D",
            description="2D bounding boxes, polygons, and masks",
        ),
        NamedVocabularyEntry(
            name="3D",
            description="3D bounding boxes, polygons, and masks",
        ),
    ],
    metadata_types=[
        NamedVocabularyEntry(name="IR", description="Infrared data"),
        NamedVocabularyEntry(name="Pulse", description="Plasma state data"),
        NamedVocabularyEntry(
            name="StrikeLine",
            description="Strike line description",
        ),
    ],
    criticalities=[
        CriticalityVocabularyEntry(
            level="Low",
            description="Low priority event",
        ),
        CriticalityVocabularyEntry(
            level="Medium",
            description="Medium priority event",
        ),
        CriticalityVocabularyEntry(
            level="High",
            description="High priority event",
        ),
    ],
    categories=[
        NamedVocabularyEntry(
            name="ufo",
            description="Moving particle in the vessel",
        ),
        NamedVocabularyEntry(
            name="hotspot",
            description="Localised overheating",
        ),
        NamedVocabularyEntry(
            name="arcing",
            description="Electrical arcing event",
        ),
        NamedVocabularyEntry(
            name="strike line",
            description="Plasma strike line",
        ),
        NamedVocabularyEntry(
            name="unknown",
            description="Uncategorised event",
        ),
    ],
    methods=[
        MethodVocabularyEntry(
            name="Manual",
            is_manual=True,
            description="Human annotation",
        ),
        MethodVocabularyEntry(
            name="Automatic",
            is_manual=False,
            description="Algorithm detection",
        ),
        MethodVocabularyEntry(
            name="Auto-Validated",
            is_manual=True,
            description="Algorithm detection with human validation",
        ),
    ],
    statuses=[
        NamedVocabularyEntry(
            name="New",
            description="Newly created event",
        ),
        NamedVocabularyEntry(
            name="Reviewed",
            description="Event has been reviewed",
        ),
        NamedVocabularyEntry(
            name="Validated",
            description="Event has been validated",
        ),
    ]
)