"""Tools for different creative domains: text, image, music, code art."""

from typing import Literal
from pydantic import BaseModel, Field


# ---------------------------------------------------------------------------
# Schemas
# ---------------------------------------------------------------------------

class TextGenerationInput(BaseModel):
    prompt: str = Field(description="The creative writing prompt")
    genre: str = Field(
        default="general",
        description="Literary genre (e.g. fantasy, sci-fi, poetry, noir)",
    )
    tone: str = Field(
        default="neutral",
        description="Desired tone (e.g. whimsical, dark, humorous, epic)",
    )
    max_words: int = Field(default=200, ge=10, le=5000, description="Approximate word count")


class TextGenerationOutput(BaseModel):
    genre: str
    tone: str
    outline: list[str]
    suggested_opening: str
    word_count_estimate: int


class ImagePromptInput(BaseModel):
    subject: str = Field(description="Main subject of the image")
    style: str = Field(
        default="photorealistic",
        description="Visual style (e.g. oil painting, watercolor, pixel art, 3D render)",
    )
    mood: str = Field(default="serene", description="Emotional tone of the scene")
    aspect_ratio: str = Field(
        default="16:9", description="Desired aspect ratio (e.g. 16:9, 1:1, 4:3)"
    )
    reference_artist: str | None = Field(
        default=None, description="Optional artist to emulate"
    )


class ImagePromptOutput(BaseModel):
    engineered_prompt: str
    negative_prompt: str
    parameters: dict
    style_notes: list[str]


class MusicDescriptionInput(BaseModel):
    concept: str = Field(description="Core concept or feeling for the piece")
    genre: str = Field(default="ambient", description="Musical genre")
    mood: str = Field(default="contemplative", description="Mood to convey")
    instruments: list[str] = Field(
        default_factory=lambda: ["piano", "synth"],
        description="Suggested instruments",
    )
    duration_seconds: int = Field(default=120, ge=15, le=600)


class MusicDescriptionOutput(BaseModel):
    bpm: int
    key: str
    structure: list[str]
    instrument_roles: dict[str, str]
    production_notes: list[str]


class CodeArtInput(BaseModel):
    concept: str = Field(description="The artistic concept for the code art")
    language: str = Field(
        default="python",
        description="Target language (e.g. python, javascript, glsl, svg)",
    )
    technique: str = Field(
        default="generative",
        description="Art technique (generative, ascii, glsl, turtle, canvas)",
    )
    dimensions: str = Field(default="800x600", description="Canvas dimensions if applicable")


class CodeArtOutput(BaseModel):
    technique: str
    approach_description: str
    pseudocode: str
    libraries: list[str]
    variation_suggestions: list[str]


# ---------------------------------------------------------------------------
# Tool implementations
# ---------------------------------------------------------------------------

def text_generation_tool(input_data: TextGenerationInput) -> TextGenerationOutput:
    """Generate a structured creative-writing outline and suggested opening.

    This tool acts as a brainstorming assistant — it doesn't call an LLM
    but produces production-quality scaffolding for writers.
    """
    genre_keywords = {
        "fantasy": ["worldbuilding", "magic system", "hero's journey", "ancient prophecy"],
        "sci-fi": ["technology premise", "future society", "ethical dilemma", "world-state"],
        "poetry": ["meter", "rhyme scheme", "imagery", "emotional arc"],
        "noir": ["hard-boiled tone", "moral ambiguity", "urban decay", "femme/homme fatale"],
    }
    keywords = genre_keywords.get(input_data.genre.lower(), ["plot", "character", "setting"])

    outline = [
        f"1. {keywords[0].title()} — Establish the core premise and atmosphere.",
        f"2. {keywords[1].title()} — Introduce conflict and raise stakes.",
        f"3. {keywords[2].title()} — Develop turning point / revelation.",
        f"4. {keywords[3].title()} — Resolution with {input_data.tone} undertones.",
    ]

    return TextGenerationOutput(
        genre=input_data.genre,
        tone=input_data.tone,
        outline=outline,
        suggested_opening=(
            f"**{input_data.tone.title()} Opening** — "
            f"A story about {input_data.prompt[:80]}… "
            f"begins not with a bang, but with the quiet weight of {keywords[0]}."
        ),
        word_count_estimate=input_data.max_words,
    )


def image_prompt_tool(input_data: ImagePromptInput) -> ImagePromptOutput:
    """Engineer a detailed, ready-to-use image generation prompt.

    Packs subject, style, mood, and optional artist reference into a
    structured prompt string with companion negative prompt.
    """
    artist_clause = f", in the style of {input_data.reference_artist}" if input_data.reference_artist else ""

    engineered = (
        f"A {input_data.mood} scene of {input_data.subject}, "
        f"rendered in {input_data.style}{artist_clause}, "
        f"{input_data.aspect_ratio} aspect ratio, "
        f"soft lighting, highly detailed, atmospheric"
    )

    negated = "blurry, low quality, distorted, oversaturated, text, watermark, cropped"

    params = {
        "aspect_ratio": input_data.aspect_ratio,
        "style": input_data.style,
        "mood": input_data.mood,
        "cfg_scale": 7.5,
        "steps": 30,
        "sampler": "DPM++ 2M Karras",
    }

    notes = [
        f"Consider a {input_data.mood} color palette — desaturated blues or warm ambers.",
        f"Depth-of-field can emphasize the '{input_data.subject}' element.",
        "Add atmospheric haze for depth.",
    ]

    return ImagePromptOutput(
        engineered_prompt=engineered,
        negative_prompt=negated,
        parameters=params,
        style_notes=notes,
    )


def music_description_tool(input_data: MusicDescriptionInput) -> MusicDescriptionOutput:
    """Describe a musical composition structure from a conceptual prompt.

    Generates BPM, key, structure, and production notes for any genre.
    """
    genre_bpm = {
        "ambient": (70, "C minor"),
        "electronic": (128, "G minor"),
        "hip-hop": (92, "D minor"),
        "classical": (80, "A minor"),
        "jazz": (110, "Bb major"),
        "rock": (130, "E minor"),
        "pop": (120, "C major"),
    }
    bpm, key = genre_bpm.get(input_data.genre.lower(), (100, "C major"))

    structure = [
        "Intro (4 bars) — Establish atmosphere with texture",
        f"Verse A (8 bars) — Introduce {input_data.instruments[0] if input_data.instruments else 'lead'} motif",
        "Chorus (8 bars) — Full arrangement, emotional peak",
        f"Verse B (8 bars) — Variation, add {input_data.instruments[1] if len(input_data.instruments) > 1 else 'drone'} layer",
        "Bridge (8 bars) — Modulation / breakdown",
        "Chorus (8 bars) — Return with dynamics",
        "Outro (4 bars) — Fade / resolution",
    ]

    roles = {}
    for i, inst in enumerate(input_data.instruments):
        role_map = [
            "Melodic lead / thematic carrier",
            "Harmonic pad / atmosphere",
            "Rhythmic foundation",
            "Accent / counter-melody",
            "Texture / ear-candy",
        ]
        roles[inst] = role_map[i % len(role_map)]

    return MusicDescriptionOutput(
        bpm=bpm,
        key=key,
        structure=structure,
        instrument_roles=roles,
        production_notes=[
            f"Suggested BPM: {bpm} in {key}.",
            f"Lead with {input_data.instruments[0] if input_data.instruments else 'piano'}, "
            f"layer {input_data.instruments[1] if len(input_data.instruments) > 1 else 'texture'} pads underneath.",
            "Use side-chain compression to glue the mix.",
            "Automate reverb send for dreamy breakdown sections.",
        ],
    )


def code_art_tool(input_data: CodeArtInput) -> CodeArtOutput:
    """Generate a code-art concept, approach, and pseudocode.

    Bridges artistic concepts with technical implementation strategies.
    """
    lib_map = {
        "python": ["Pillow", "numpy", "turtle", "pygame", "manim"],
        "javascript": ["p5.js", "three.js", "D3.js", "Canvas API"],
        "glsl": ["shadertoy", "glslify", "three.js custom shaders"],
    }
    tech_notes = {
        "generative": (
            "Use a seed-based pseudo-random number generator to drive "
            "position, color, and shape parameters. Each seed yields a "
            "unique but reproducible composition."
        ),
        "ascii": (
            "Map pixel brightness values to a character ramp "
            "('@%#*+=-:. '). Process frames sequentially for animation."
        ),
        "glsl": (
            "Write a fragment shader that computes color per pixel "
            "based on normalized coordinates, time uniform, and noise functions."
        ),
        "turtle": (
            "Use recursive L-systems or fractal rules. Each turtle "
            "instruction (forward, turn, pen up/down) maps to a line segment."
        ),
        "canvas": (
            "Use the HTML Canvas 2D API. Build a compositor that layers "
            "shapes, gradients, and blend modes procedurally."
        ),
    }

    return CodeArtOutput(
        technique=input_data.technique,
        approach_description=tech_notes.get(
            input_data.technique, "Generate art through algorithmic composition."
        ),
        pseudocode=(
            f"// {input_data.concept}\n"
            f"// Using {input_data.technique} in {input_data.language}\n\n"
            f"function setup():\n"
            f"  canvas = createCanvas({input_data.dimensions})\n"
            f"  seed = random(0, 99999)\n\n"
            f"function draw():\n"
            f"  for each element in composition:\n"
            f"    apply_style(element, time)\n"
            f"    render(element)\n\n"
            f"function apply_style(el, t):\n"
            f"  el.color = lerpColor(palette, noise(el.pos, t))\n"
            f"  el.scale = sin(t * 0.5 + el.index) * 0.5 + 1.0\n"
        ),
        libraries=lib_map.get(input_data.language.lower(), ["Pillow"]),
        variation_suggestions=[
            "Change the color palette to something complementary.",
            "Add interactivity — mouse position controls a parameter.",
            "Introduce a particle system for organic movement.",
            "Layer multiple algorithms (e.g., noise + fractal).",
            "Export frames for a GIF loop.",
        ],
    )
