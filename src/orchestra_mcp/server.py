"""orchestra-mcp server — FastMCP entry point.

Run:
    python -m orchestra_mcp.server
    # or after pip install:
    orchestra-mcp
"""

import sys

from fastmcp import FastMCP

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
from orchestra_mcp.tools.composer import ComposeInput, compose_tool
from orchestra_mcp.tools.style_transfer import StyleTransferInput, style_transfer_tool
from orchestra_mcp.tools.constraint_engine import ConstraintEngineInput, constraint_engine_tool

# ---------------------------------------------------------------------------
# Create the MCP server
# ---------------------------------------------------------------------------

server = FastMCP(
    "orchestra-mcp",
    instructions="A creative MCP server that coordinates multiple AI models/tools "
    "for multi-modal creative workflows. Works as a workflow orchestrator, "
    "style-transfer engine, and creative constraint generator.",
    version="0.1.0",
)

# ---------------------------------------------------------------------------
# Creative Domain Tools
# ---------------------------------------------------------------------------

@server.tool()
def generate_text(input_data: TextGenerationInput) -> dict:
    """Generate a structured creative-writing outline and suggested opening.

    Use this when you need a scaffold for a story, poem, or other text piece.
    Provide a prompt, genre, tone, and word count.
    """
    result = text_generation_tool(input_data)
    return result.model_dump()


@server.tool()
def engineer_image_prompt(input_data: ImagePromptInput) -> dict:
    """Engineer a detailed, ready-to-use image generation prompt.

    Use this to craft high-quality prompts for tools like Midjourney,
    Stable Diffusion, or DALL-E.
    """
    result = image_prompt_tool(input_data)
    return result.model_dump()


@server.tool()
def describe_music(input_data: MusicDescriptionInput) -> dict:
    """Describe a musical composition structure from a conceptual prompt.

    Generates BPM, key, structure, instrument roles, and production notes.
    """
    result = music_description_tool(input_data)
    return result.model_dump()


@server.tool()
def generate_code_art(input_data: CodeArtInput) -> dict:
    """Generate a code-art concept, approach, and pseudocode.

    Bridges artistic concepts with technical implementation strategies
    in Python, JavaScript, GLSL, and more.
    """
    result = code_art_tool(input_data)
    return result.model_dump()


# ---------------------------------------------------------------------------
# Orchestration Tool
# ---------------------------------------------------------------------------

@server.tool()
def compose(input_data: ComposeInput) -> dict:
    """Orchestrate a multi-step creative workflow across selected domains.

    Each iteration feeds output from earlier steps into later steps,
    creating an interconnected creative pipeline. Use this as the
    primary entry point for multi-modal projects.
    """
    result = compose_tool(input_data)
    return result.model_dump()


# ---------------------------------------------------------------------------
# Style Transfer Tool
# ---------------------------------------------------------------------------

@server.tool()
def style_transfer(input_data: StyleTransferInput) -> dict:
    """Analyze a source style and suggest how to apply it to a different domain.

    Extracts a style signature from a source domain (text, image, music, code_art)
    and builds a cross-domain transfer plan for the target domain.
    """
    result = style_transfer_tool(input_data)
    return result.model_dump()


# ---------------------------------------------------------------------------
# Constraint Engine Tool
# ---------------------------------------------------------------------------

@server.tool()
def generate_constraints(input_data: ConstraintEngineInput) -> dict:
    """Generate creative constraints to spark ideas and push boundaries.

    Returns format constraints, meta-constraints, and cross-domain thought
    prompts tailored to the specified creative domain.
    """
    result = constraint_engine_tool(input_data)
    return result.model_dump()


# ---------------------------------------------------------------------------
# CLI entry point
# ---------------------------------------------------------------------------

def main():
    """Run the server via CLI. Delegates to FastMCP's run()."""
    server.run()


if __name__ == "__main__":
    main()
