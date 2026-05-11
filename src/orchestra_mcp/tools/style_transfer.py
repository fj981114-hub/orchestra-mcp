"""Style-transfer tool — analyzes style from one domain and applies it to another."""

from typing import Literal
from pydantic import BaseModel, Field


# ---------------------------------------------------------------------------
# Schemas
# ---------------------------------------------------------------------------

class StyleSignature(BaseModel):
    """Represents the extracted style characteristics of a piece of content."""

    domain: str
    key_elements: list[str]
    color_or_tone_palette: list[str]
    rhythm_or_pacing: str
    structural_patterns: list[str]
    emotional_quality: str


class StyleTransferInput(BaseModel):
    source_domain: Literal["text", "image", "music", "code_art"] = Field(
        description="Domain of the source content"
    )
    source_description: str = Field(
        description="A concise description of the source content's style"
    )
    target_domain: Literal["text", "image", "music", "code_art"] = Field(
        description="Target domain to apply the style to"
    )
    target_subject: str = Field(
        description="What the target content should be about"
    )
    preserve_aspects: list[str] = Field(
        default_factory=lambda: ["mood", "structural_pattern"],
        description="Style aspects to preserve across the transfer",
    )


class StyleTransferOutput(BaseModel):
    extracted_signature: StyleSignature
    transfer_plan: list[str]
    target_suggestion: str
    cross_domain_notes: list[str]


# ---------------------------------------------------------------------------
# Style analysis heuristics
# ---------------------------------------------------------------------------

_DOMAIN_FINGERPRINTS: dict[str, dict] = {
    "text": {
        "elements": ["word choice", "sentence rhythm", "metaphor density", "narrative voice"],
        "structure": ["paragraph flow", "chapter breaks", "dialogue patterns"],
    },
    "image": {
        "elements": ["color palette", "brushwork", "lighting", "composition"],
        "structure": ["rule of thirds", "depth layers", "focal points"],
    },
    "music": {
        "elements": ["timbre", "harmony", "dynamics", "articulation"],
        "structure": ["verse-chorus form", "motif development", "tension-release arc"],
    },
    "code_art": {
        "elements": ["algorithmic parameters", "random seed strategy", "color math"],
        "structure": ["loop-based composition", "recursive depth", "transformation stack"],
    },
}


def style_transfer_tool(input_data: StyleTransferInput) -> StyleTransferOutput:
    """Analyze a source style and suggest how to apply it to a different domain."""
    src = _DOMAIN_FINGERPRINTS.get(input_data.source_domain, {})
    tgt = _DOMAIN_FINGERPRINTS.get(input_data.target_domain, {})

    extract = StyleSignature(
        domain=input_data.source_domain,
        key_elements=src.get("elements", []),
        color_or_tone_palette=[
            "high contrast",
            "warm undertones",
            "desaturated midtones",
        ],
        rhythm_or_pacing=(
            "Slow, deliberate cadence with periodic bursts of intensity"
        ),
        structural_patterns=src.get("structure", []),
        emotional_quality=input_data.source_description.split(".")[0]
        if "." in input_data.source_description
        else input_data.source_description,
    )

    # Build a transfer plan mapping source elements to target equivalents
    transfer_mapping = {
        "text->image": [
            "Map narrative mood to a color palette (sad→desaturated blues, joy→warm yellows).",
            "Translate sentence rhythm into visual rhythm — short quick sentences become staccato brush strokes.",
            "Turn metaphors into visual juxtapositions.",
        ],
        "text->music": [
            "Map sentence cadence to note duration and phrasing.",
            "Translate emotional tone into chord progressions (minor/major).",
            "Turn narrative tension-release into dynamic crescendos and fades.",
        ],
        "image->text": [
            "Describe the color palette with adjectives (ochre, cerulean, sepia).",
            "Translate visual composition into paragraph structure.",
            "Turn lighting direction into mood-setting prose.",
        ],
        "image->music": [
            "Map color frequency to pitch (red→low, blue→high).",
            "Translate composition balance to stereo panning.",
            "Turn brushstroke texture to articulation (legato vs staccato).",
        ],
        "music->text": [
            "Describe melody as narrative arc (rising action → climax → resolution).",
            "Translate tempo into prose pacing (adrenaline rush vs. languid drift).",
            "Turn harmonic tension into emotional description.",
        ],
        "music->image": [
            "Map pitch range to value scale (high→light, low→dark).",
            "Translate rhythmic pattern into repeating visual motif.",
            "Turn dynamics into contrast levels.",
        ],
        "code_art->image": [
            "Expose algorithmic parameters as interactive sliders.",
            "Map random seed variations to unique print editions.",
            "Translate recursive depth to visual layering.",
        ],
        "code_art->text": [
            "Use procedural generation ideas as plot structure (branching narratives).",
            "Translate parameter spaces to choose-your-own-adventure branches.",
        ],
    }

    bridge_key = f"{input_data.source_domain}->{input_data.target_domain}"
    if input_data.source_domain == input_data.target_domain:
        transfer_plan = [
            f"Stay in the same domain ({input_data.source_domain}). "
            "Apply the extracted style to a new subject via analogous structural patterns.",
        ]
    else:
        transfer_plan = transfer_mapping.get(
            bridge_key,
            [
                "Analyze structural parallels between the two domains.",
                "Identify abstract qualities (tempo, contrast, density) that translate directly.",
                "Preserve emotional quality above all else.",
            ],
        )

    return StyleTransferOutput(
        extracted_signature=extract,
        transfer_plan=transfer_plan,
        target_suggestion=(
            f"A {input_data.target_domain} piece about '{input_data.target_subject}' "
            f"that channels the {input_data.source_domain} style of "
            f"'{input_data.source_description[:60]}' by mapping "
            f"{', '.join(input_data.preserve_aspects)} across domains."
        ),
        cross_domain_notes=[
            f"Preserving: {', '.join(input_data.preserve_aspects)}",
            "Start with the emotional quality — it's the most transferable element.",
            f"The {input_data.target_domain} medium will introduce its own constraints; "
            "lean into them rather than fighting them.",
            "Iterate: apply, review, refine across at least two passes.",
        ],
    )
