"""Compose tool — orchestrates multi-step creative workflows."""

from typing import Literal
from pydantic import BaseModel, Field

from orchestra_mcp.tools.creative_domains import (
    TextGenerationInput,
    ImagePromptInput,
    MusicDescriptionInput,
    CodeArtInput,
    text_generation_tool,
    image_prompt_tool,
    music_description_tool,
    code_art_tool,
)


# ---------------------------------------------------------------------------
# Schemas
# ---------------------------------------------------------------------------

class WorkflowStep(BaseModel):
    domain: Literal["text", "image", "music", "code_art"]
    label: str = Field(description="Human-readable step name")
    sub_prompt: str = Field(description="Domain-specific sub-prompt for this step")


class ComposeInput(BaseModel):
    seed_prompt: str = Field(description="The high-level creative brief")
    domains: list[str] = Field(
        default_factory=lambda: ["text", "image"],
        min_length=1,
        description="Creative domains to include in the workflow",
    )
    style: str = Field(
        default="surreal",
        description="Overall aesthetic or mood to thread through all steps",
    )
    iterations: int = Field(
        default=1, ge=1, le=5, description="Number of workflow cycles"
    )


class ComposeStepResult(BaseModel):
    domain: str
    label: str
    output: dict


class ComposeOutput(BaseModel):
    title: str
    style: str
    iterations_completed: int
    steps: list[ComposeStepResult]
    pipeline_metadata: dict


# ---------------------------------------------------------------------------
# Domain muxer
# ---------------------------------------------------------------------------

_DOMAIN_MAP = {
    "text": {
        "input_cls": TextGenerationInput,
        "fn": text_generation_tool,
        "default_subprompt": "Write a story that captures the essence of the brief.",
    },
    "image": {
        "input_cls": ImagePromptInput,
        "fn": image_prompt_tool,
        "default_subprompt": "Render the most vivid scene from the concept.",
    },
    "music": {
        "input_cls": MusicDescriptionInput,
        "fn": music_description_tool,
        "default_subprompt": "Compose a soundtrack that evokes the concept.",
    },
    "code_art": {
        "input_cls": CodeArtInput,
        "fn": code_art_tool,
        "default_subprompt": "Create a generative artwork based on the concept.",
    },
}


def _build_step_for_domain(domain: str, prompt: str, seed: str = ""):
    """Execute a single creative-domain step."""
    info = _DOMAIN_MAP[domain]
    context = seed or prompt

    if domain == "text":
        inp = TextGenerationInput(prompt=context, genre="fantasy", tone="surreal")
    elif domain == "image":
        inp = ImagePromptInput(subject=context, style="digital art", mood="dreamlike")
    elif domain == "music":
        inp = MusicDescriptionInput(concept=context, mood="ethereal")
    elif domain == "code_art":
        inp = CodeArtInput(concept=context, technique="generative")
    else:
        raise ValueError(f"Unknown domain: {domain}")

    result = info["fn"](inp)
    return result.model_dump()


def compose_tool(input_data: ComposeInput) -> ComposeOutput:
    """Orchestrate a multi-step creative workflow across selected domains.

    Each iteration feeds output from earlier steps into later steps,
    creating an interconnected creative pipeline.
    """
    all_steps: list[ComposeStepResult] = []

    for iteration in range(input_data.iterations):
        context = input_data.seed_prompt
        for domain in input_data.domains:
            if domain not in _DOMAIN_MAP:
                continue

            label = f"Iteration {iteration + 1} — {domain.title()}"
            output = _build_step_for_domain(domain, input_data.seed_prompt, context)
            all_steps.append(
                ComposeStepResult(domain=domain, label=label, output=output)
            )
            # Append a short summary of this step's output as context for the next
            summary = str(output.get("outline", output.get("engineered_prompt", str(output))))
            context += f"\n\n---\nFrom {domain} step: {summary[:200]}"

    return ComposeOutput(
        title=f"Orchestra Workflow: {input_data.seed_prompt[:60]}...",
        style=input_data.style,
        iterations_completed=input_data.iterations,
        steps=all_steps,
        pipeline_metadata={
            "domains_used": input_data.domains,
            "total_steps": len(all_steps),
            "orchestration_pattern": "sequential_feedforward",
            "version": "1.0.0",
        },
    )
