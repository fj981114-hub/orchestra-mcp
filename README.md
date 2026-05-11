# orchestra-mcp 🎭

**A creative MCP server that coordinates multiple AI models/tools for multi-modal creative workflows.**

Orchestra-mcp is a demonstration MCP (Model Context Protocol) server that showcases how creative AI tools can be composed into multi-step pipelines. It doesn't make real API calls — instead it works as a **workflow orchestrator**, **style-transfer engine**, and **creative constraint generator**, providing structured scaffolds that a real AI could act on.

---

## Architecture

```
                         ┌──────────────────────────────┐
                         │      MCP Client (Claude,      │
                         │      Cursor, custom app)      │
                         └──────────┬───────────────────┘
                                    │ tools: compose, generate_text,
                                    │ engineer_image_prompt, describe_music,
                                    │ generate_code_art, style_transfer,
                                    │ generate_constraints
                                    ▼
                    ┌───────────────────────────────────┐
                    │       orchestra-mcp (FastMCP)      │
                    │                                    │
                    │  ┌──────────────────────────────┐  │
                    │  │        Server Router          │  │
                    │  │  (server.py)                  │  │
                    │  └──────┬───────┬──────┬─────────┘  │
                    │         │       │      │            │
                    │         ▼       ▼      ▼            │
                    │  ┌────────┐ ┌──────┐ ┌──────────┐   │
                    │  │ Domain  │ │Com-  │ │ Style    │   │
                    │  │ Tools   │ │poser │ │ Transfer │   │
                    │  ├────────┤ ├──────┤ ├──────────┤   │
                    │  │ • text │ │Feed-  │ │ • source │   │
                    │  │ • image│ │forward│ │   style  │   │
                    │  │ • music│ │pipeline│ │   sign.  │   │
                    │  │ • code │ │across │ │ • cross-  │   │
                    │  │   art  │ │domains│ │   domain  │   │
                    │  └────────┘ └──────┘ │   plan    │   │
                    │                      └──────────┘   │
                    │  ┌────────────────────────────┐      │
                    │  │    Constraint Engine        │      │
                    │  │  • format constraints       │      │
                    │  │  • meta-constraints         │      │
                    │  │  • cross-domain prompts     │      │
                    │  └────────────────────────────┘      │
                    └──────────────────────────────────────┘
```

### Module Layout

```
src/orchestra_mcp/
├── __init__.py                    # Package metadata
├── server.py                      # FastMCP server — tool registration & CLI
└── tools/
    ├── __init__.py
    ├── creative_domains.py        # Text, image, music, code_art tools
    ├── composer.py                # Multi-step workflow orchestration
    ├── style_transfer.py          # Cross-domain style analysis & transfer
    └── constraint_engine.py       # Creative constraint generation
```

---

## Features

### 🎨 Creative Domain Tools

| Tool                  | Description                                          |
|-----------------------|------------------------------------------------------|
| `generate_text`       | Story outline & suggested opening (genre/tone/words) |
| `engineer_image_prompt` | Ready-to-use image gen prompt + negative prompt    |
| `describe_music`      | BPM, key, structure, instrument roles & production   |
| `generate_code_art`   | Code art concept, pseudocode, library suggestions    |

### 🎼 Compose (Orchestrator)

The `compose` tool takes a high-level creative brief and orchestrates a multi-step pipeline across any combination of domains. Each iteration feeds output from earlier steps as context into later steps.

```
Prompt: "A cyberpunk garden at dawn"
  ├── Iteration 1 — Text    →  Story outline
  ├── Iteration 1 — Image   →  Image prompt
  ├── Iteration 1 — Music   →  Music description
  └── Iteration 1 — CodeArt →  Generative art concept
```

### 🔄 Style Transfer

Analyzes the style signature of a source domain and produces a cross-domain transfer plan:

- Text  → Image   (mood → palette, rhythm → brush strokes)
- Image → Music   (color → pitch, composition → panning)
- Music → Text    (melody → narrative arc, tempo → pacing)
- And all other combinations

### 🧩 Constraint Engine

Generates creative constraints to spark ideas:

- **Format constraints** — restrictions on the creative process
- **Meta-constraints** — constraints about how to use constraints
- **Cross-domain prompts** — lateral thinking triggers

---

## Installation

### Using pip (recommended)

```bash
# From the project directory
pip install -e .

# Or install directly
pip install orchestra-mcp
```

### From source

```bash
git clone <repo-url>
cd orchestra-mcp
pip install -e .
```

### Dependencies

- Python 3.11+
- fastmcp >= 3.2.0

---

## Usage

### Running the server

```bash
# As a module (during development)
python -m orchestra_mcp.server

# Via installed CLI
orchestra-mcp

# With specific transport (default: stdio)
orchestra-mcp --transport sse --port 8080
```

### Example: calling tools from Python

```python
from orchestra_mcp.tools.composer import ComposeInput, compose_tool
from orchestra_mcp.tools.constraint_engine import ConstraintEngineInput, constraint_engine_tool

# Orchestrate a multi-modal workflow
result = compose_tool(ComposeInput(
    seed_prompt="A neon-lit garden on an alien world",
    domains=["text", "image", "music"],
    style="cyberpunk",
    iterations=1,
))
print(result.pipeline_metadata)

# Generate creative constraints
constraints = constraint_engine_tool(ConstraintEngineInput(
    domain="text",
    difficulty="hard",
    count=3,
))
print(constraints.challenge_pack)
```

---

## MCP Configuration Examples

### Claude Desktop

Add to your `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "orchestra-mcp": {
      "command": "orchestra-mcp",
      "args": [],
      "env": {}
    }
  }
}
```

### Cursor

Add to your `.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "orchestra-mcp": {
      "command": "orchestra-mcp",
      "args": [],
      "env": {}
    }
  }
}
```

### VS Code (GitHub Copilot)

Add to your VS Code settings (`settings.json`):

```json
{
  "github.copilot.chat.mcpServers": {
    "orchestra-mcp": {
      "command": "orchestra-mcp",
      "args": []
    }
  }
}
```

### Custom MCP client (stdio)

```python
import subprocess
import json

proc = subprocess.Popen(
    ["orchestra-mcp"],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    text=True,
)

# Send a tool request (MCP JSON-RPC)
request = {
    "jsonrpc": "2.0",
    "id": 1,
    "method": "tools/call",
    "params": {
        "name": "generate_constraints",
        "arguments": {
            "input_data": {
                "domain": "code_art",
                "difficulty": "medium",
                "count": 3
            }
        }
    }
}

proc.stdin.write(json.dumps(request) + "\n")
proc.stdin.flush()
response = proc.stdout.readline()
print(json.loads(response))
```

---

## Tools Reference

### `generate_text`
| Parameter   | Type   | Default     | Description                          |
|-------------|--------|-------------|--------------------------------------|
| prompt      | string | —           | Creative writing prompt (required)   |
| genre       | string | "general"   | Literary genre                       |
| tone        | string | "neutral"   | Desired tone                         |
| max_words   | int    | 200         | Approximate word count (10–5000)     |

### `engineer_image_prompt`
| Parameter       | Type   | Default           | Description                    |
|-----------------|--------|-------------------|--------------------------------|
| subject         | string | —                 | Main subject (required)        |
| style           | string | "photorealistic"  | Visual style                   |
| mood            | string | "serene"          | Emotional tone                 |
| aspect_ratio    | string | "16:9"            | Aspect ratio                   |
| reference_artist| string | null              | Artist to emulate (optional)   |

### `describe_music`
| Parameter        | Type   | Default         | Description                   |
|------------------|--------|-----------------|-------------------------------|
| concept          | string | —               | Core concept (required)       |
| genre            | string | "ambient"       | Musical genre                 |
| mood             | string | "contemplative" | Mood                          |
| instruments      | array  | ["piano","synth"]| Suggested instruments        |
| duration_seconds | int    | 120             | Duration (15–600s)            |

### `generate_code_art`
| Parameter  | Type   | Default      | Description                    |
|------------|--------|--------------|--------------------------------|
| concept    | string | —            | Artistic concept (required)    |
| language   | string | "python"     | Target language                |
| technique  | string | "generative" | Art technique                  |
| dimensions | string | "800x600"    | Canvas dimensions              |

### `compose`
| Parameter  | Type   | Default     | Description                          |
|------------|--------|-------------|--------------------------------------|
| seed_prompt| string | —           | High-level creative brief (required) |
| domains    | array  | ["text","image"] | Domains to include              |
| style      | string | "surreal"   | Overall aesthetic                    |
| iterations | int    | 1           | Workflow cycles (1–5)                |

### `style_transfer`
| Parameter         | Type   | Default         | Description                         |
|-------------------|--------|-----------------|-------------------------------------|
| source_domain     | string | —               | Source domain (required)            |
| source_description| string | —               | Source style desc. (required)       |
| target_domain     | string | —               | Target domain (required)            |
| target_subject    | string | —               | Target subject (required)           |
| preserve_aspects  | array  | ["mood","structural_pattern"] | Aspects to preserve |

### `generate_constraints`
| Parameter          | Type    | Default  | Description                        |
|--------------------|---------|----------|------------------------------------|
| domain             | string  | —        | Creative domain (required)         |
| difficulty         | string  | "medium" | easy / medium / hard               |
| count              | int     | 3        | Number of constraints (1–10)       |
| include_meta       | bool    | true     | Include meta-constraints           |
| include_cross_domain| bool   | true     | Include cross-domain prompts       |

---

## Development

```bash
# Install in editable mode
pip install -e .

# Run linting
pip install ruff
ruff check src/
```

## License

MIT
