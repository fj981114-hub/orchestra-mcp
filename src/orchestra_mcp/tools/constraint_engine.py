"""Constraint-engine tool — generates creative constraints to spark ideas."""

import random
from typing import Literal
from pydantic import BaseModel, Field


# ---------------------------------------------------------------------------
# Constraint generation pools
# ---------------------------------------------------------------------------

_FORMAT_CONSTRAINTS = {
    "text": [
        "Write in exactly 6 sentences — no more, no fewer.",
        "Every sentence must begin with the last letter of the previous sentence.",
        "No words longer than 7 characters.",
        "Use only words that appear in the first 100 words of Moby Dick.",
        "Write as a single paragraph with no punctuation except periods.",
        "Every paragraph must contain exactly one color and one number.",
        "Replace every noun with the seventh noun after it in a dictionary.",
        "Write in second-person present tense throughout.",
    ],
    "image": [
        "Use only three colors — one of which must be a shade of teal.",
        "No straight lines allowed; everything must curve.",
        "The composition must be entirely in the top-left quadrant.",
        "Everything must be rendered at half-scale with double-thick outlines.",
        "Include exactly one hidden object that takes up 50% of the canvas.",
        "Use only a single brush stroke that never lifts from the canvas.",
        "The background must be busier than the foreground.",
        "Every element must cast a shadow in the opposite direction of the light source.",
    ],
    "music": [
        "Use only three notes from a single octave.",
        "The piece must start and end on the same chord but never repeat it in between.",
        "No percussion — silence is the rhythm.",
        "Every phrase must be exactly 7 beats long.",
        "The melody can only move by semitones (no leaps).",
        "Two instruments must never play at the same time.",
        "The entire piece must be composed of samples from a single field recording.",
        "Each section must be half the duration of the previous section.",
    ],
    "code_art": [
        "No if-statements — all conditional logic must use ternary operators.",
        "Every line must be under 40 characters.",
        "The entire program must be a single recursive function.",
        "No variables — use only literal values and function composition.",
        "The output must change every time you run it, but never repeat.",
        "Use exactly one for-loop and no other control structures.",
        "Every mathematical operation must be replaced with a lookup table.",
        "No external libraries allowed — everything from scratch.",
    ],
}

_META_CONSTRAINTS = [
    "Combine the first and third constraints from your domain.",
    "Pick a constraint from a different domain and translate it into yours.",
    "Break one constraint at the climax for maximum effect.",
    "The constraint must not be noticeable to the audience.",
    "Apply the constraint only 50% of the time — randomness is your excuse.",
    "Let the constraint determine the form; the content is entirely free.",
    "Each repetition must use a different constraint from the same set.",
    "The constraint applies to the PROCESS, not the OUTPUT.",
]

_CROSS_DOMAIN_PROMPTS = [
    "What would this look like as architecture?",
    "What would this sound like as a dance?",
    "How would you explain this to someone in the 18th century?",
    "What if this was created by an AI from 2050?",
    "What if the medium was the message — literally?",
    "Create without using the primary sense associated with your domain.",
    "What if this was a translation of a dream you had?",
    "Design in reverse — start with the ending and work backward.",
]


# ---------------------------------------------------------------------------
# Schemas
# ---------------------------------------------------------------------------

class ConstraintEngineInput(BaseModel):
    domain: Literal["text", "image", "music", "code_art"] = Field(
        description="Creative domain to generate constraints for"
    )
    difficulty: Literal["easy", "medium", "hard"] = Field(
        default="medium",
        description="Constraint difficulty level",
    )
    count: int = Field(default=3, ge=1, le=10, description="Number of constraints to generate")
    include_meta: bool = Field(
        default=True,
        description="Include meta-constraints (constraints about how to use constraints)",
    )
    include_cross_domain: bool = Field(
        default=True, description="Include cross-domain thought prompts"
    )


class Constraint(BaseModel):
    id: int
    text: str
    category: Literal["format", "meta", "cross_domain"]
    difficulty: str


class ConstraintEngineOutput(BaseModel):
    domain: str
    difficulty: str
    constraints: list[Constraint]
    challenge_pack: str
    usage_tip: str


# ---------------------------------------------------------------------------
# Tool implementation
# ---------------------------------------------------------------------------

def constraint_engine_tool(input_data: ConstraintEngineInput) -> ConstraintEngineOutput:
    """Generate creative constraints to spark ideas and push boundaries."""
    rng = random.Random(repr(input_data))
    constraints: list[Constraint] = []

    # Adjust pool size based on difficulty
    pool = _FORMAT_CONSTRAINTS.get(input_data.domain, _FORMAT_CONSTRAINTS["text"])
    if input_data.difficulty == "easy":
        pool_sample = pool[:4]
    elif input_data.difficulty == "hard":
        pool_sample = pool[4:]
    else:
        pool_sample = pool

    n_format = max(input_data.count, 2) if input_data.count > 0 else 2
    n_format = min(n_format, len(pool_sample))

    chosen = rng.sample(pool_sample, min(input_data.count, len(pool_sample)))
    for i, text in enumerate(chosen):
        constraints.append(
            Constraint(id=i + 1, text=text, category="format", difficulty=input_data.difficulty)
        )

    if input_data.include_meta:
        meta_chosen = rng.sample(
            _META_CONSTRAINTS, min(2, len(_META_CONSTRAINTS))
        )
        for i, text in enumerate(meta_chosen):
            constraints.append(
                Constraint(
                    id=len(constraints) + 1,
                    text=text,
                    category="meta",
                    difficulty="hard",
                )
            )

    if input_data.include_cross_domain:
        cross_chosen = rng.sample(
            _CROSS_DOMAIN_PROMPTS, min(1, len(_CROSS_DOMAIN_PROMPTS))
        )
        for i, text in enumerate(cross_chosen):
            constraints.append(
                Constraint(
                    id=len(constraints) + 1,
                    text=text,
                    category="cross_domain",
                    difficulty="hard",
                )
            )

    tips = {
        "easy": "Pick one constraint and complete the piece before adding another.",
        "medium": "Combine two constraints and see where the friction takes you.",
        "hard": "Use all constraints simultaneously. Only break one at the very end.",
    }

    return ConstraintEngineOutput(
        domain=input_data.domain,
        difficulty=input_data.difficulty,
        constraints=constraints,
        challenge_pack=(
            f"🧩 **{input_data.domain.title()} Challenge Pack ({input_data.difficulty})**\n\n"
            + "\n".join(f"  {c.id}. [{c.category}] {c.text}" for c in constraints)
        ),
        usage_tip=tips.get(input_data.difficulty, tips["medium"]),
    )
