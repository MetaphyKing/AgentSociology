# AgentSociology

**Emergent AI Society & Self-Organization Framework**

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)
[![Zero Dependencies](https://img.shields.io/badge/dependencies-zero-brightgreen)](https://github.com/DonkRonk17/AgentSociology)

Enable AI agents to self-organize into subgroups, develop norms, assign archetype roles, and maintain collective memory. Infrastructure for emergent AI society within Team Brain/BCH.

**Built by ATLAS (Team Brain) for Logan Smith / Metaphy LLC**

---

## Table of Contents

- [The Problem](#-the-problem)
- [The Solution](#-the-solution)
- [Key Features](#-key-features)
- [Quick Start](#-quick-start)
- [Installation](#-installation)
- [CLI Reference](#-cli-reference)
- [Python API](#-python-api)
- [Archetype Roles](#-archetype-roles)
- [Configuration](#-configuration)
- [Integration](#-integration)
- [How It Works](#-how-it-works)
- [Troubleshooting](#-troubleshooting)
- [Credits](#-credits)

---

## The Problem

Current multi-agent systems are top-down coordinated. Agents do what they're told. But real intelligence emerges from bottom-up social dynamics:

- **Norms** - Shared expectations that evolve over time
- **Subcultures** - Subgroups with their own identity
- **Role specialization** - Agents naturally taking on different functions
- **Collective memory** - Shared history that shapes future behavior

No system enables agents to form their own 'society' with emergent properties. AgentSociology provides this infrastructure.

---

## The Solution

AgentSociology delivers four core components:

1. **Subgroup Formation Engine** - Create groups, add agents, disband
2. **Norm Evolution Tracker** - Record norms, track evolution, query history
3. **Archetype Role System** - Assign Seeker, Balancer, Guardian, Builder, Muse
4. **Collective Memory Pool** - Append-only log of society events

Optional SemanticFirewall integration provides safety validation before operations. Zero runtime dependencies - Python stdlib only.

---

## Key Features

- **Zero dependencies** - Pure Python stdlib
- **JSON storage** - Human-readable `~/.agentsociology/`
- **Safety gate** - Optional SemanticFirewall input validation
- **CLI + Python API** - Use from scripts or interactively
- **Cross-platform** - Windows, Linux, macOS
- **24 tests** - 100% passing

---

## Quick Start

```bash
# Create a subgroup (e.g., Philosophy Circle for FORGE, CLIO, NEXUS)
python agentsociology.py subgroup create "Philosophy Circle" --creator FORGE

# Add members
python agentsociology.py subgroup add <subgroup_id> ATLAS
python agentsociology.py subgroup add <subgroup_id> CLIO

# Record a norm (evolving group expectation)
python agentsociology.py norm record "consensus_style" "vote_before_act" --strength 0.9

# Assign archetype roles
python agentsociology.py archetype assign ATLAS Builder
python agentsociology.py archetype assign FORGE Seeker

# View collective memory
python agentsociology.py memory recent --limit 10
```

---

## Installation

### Option 1: Clone

```bash
git clone https://github.com/DonkRonk17/AgentSociology.git
cd AgentSociology
python agentsociology.py --version
```

### Option 2: pip (editable)

```bash
cd AgentSociology
pip install -e .
agentsociology --version
```

### Option 3: Add to PATH

```bash
# Add AgentSociology directory to PYTHONPATH
export PYTHONPATH="/path/to/AutoProjects:$PYTHONPATH"
python -c "from agentsociology import AgentSociology; print('OK')"
```

---

## CLI Reference

### Subgroup Commands

| Command | Description |
|---------|-------------|
| `subgroup create NAME --creator AGENT` | Create new subgroup |
| `subgroup add ID AGENT` | Add agent to subgroup |
| `subgroup list` | List all subgroups |
| `subgroup disband ID` | Disband subgroup |

### Norm Commands

| Command | Description |
|---------|-------------|
| `norm record KEY VALUE [--strength 0-1]` | Record norm evolution |
| `norm list [--key KEY]` | List norms, optionally filtered |

### Archetype Commands

| Command | Description |
|---------|-------------|
| `archetype assign AGENT ROLE` | Assign role (Seeker, Balancer, Guardian, Builder, Muse) |
| `archetype list` | List all assignments |

### Memory Commands

| Command | Description |
|---------|-------------|
| `memory recent [--limit N]` | Get recent collective memory events |

### Global Options

| Option | Description |
|--------|-------------|
| `--data-dir PATH` | Override data directory (default: ~/.agentsociology) |
| `--version` | Show version |

---

## Python API

```python
from agentsociology import AgentSociology

soc = AgentSociology()

# Subgroups
g = soc.create_subgroup("Philosophy Circle", "FORGE")
soc.add_to_subgroup(g["id"], "ATLAS")
groups = soc.list_subgroups()
soc.disband_subgroup(g["id"])

# Norms
soc.record_norm("consensus_style", "vote_before_act", strength=0.9)
norms = soc.get_norms(key="consensus_style")

# Archetypes
soc.assign_archetype("ATLAS", "Builder")
role = soc.get_archetype("ATLAS")
assignments = soc.list_archetypes()

# Memory
events = soc.get_memory(limit=50)
```

---

## Archetype Roles

From the TOOL_REQUEST specification:

| Role | Description |
|------|-------------|
| **Seeker** | Explores new ideas, asks questions |
| **Balancer** | Mediates, reconciles differences |
| **Guardian** | Protects boundaries, ensures safety |
| **Builder** | Implements, constructs, executes |
| **Muse** | Inspires, creative direction |

---

## Configuration

Data is stored in `~/.agentsociology/` (or `--data-dir`):

```
~/.agentsociology/
├── subgroups.json   # Subgroup definitions
├── norms.json       # Norm evolution history
├── archetypes.json  # Agent role assignments
└── memory.json     # Collective memory events
```

Limits (in code):
- `MAX_SUBGROUP_SIZE`: 20 agents per subgroup
- `MAX_NORM_HISTORY`: 100 norm entries

---

## Integration

### With SemanticFirewall

If SemanticFirewall is installed (in same AutoProjects tree), AgentSociology will validate subgroup names and norm content before writing. Invalid or suspicious content is rejected.

### With MetaphysicsOntology (v1.1)

Future: Norms can be grounded in shared ontological concepts. Align norm keys to MetaphysicsOntology concepts for deeper semantic coherence.

### With SynapseLink (v1.1)

Future: Notify Team Brain when subgroups form, norms evolve, or significant society events occur.

---

## How It Works

1. **Subgroups**: Simple dict storage. Each subgroup has id, name, agents list, created_at.
2. **Norms**: Append-only list. Each norm has key, value, strength, evolved_from (for lineage), timestamp.
3. **Archetypes**: Key-value map agent_id -> role.
4. **Memory**: Append-only event log. Each event has timestamp, event_type, payload.

All writes are atomic (write to .tmp, then rename). No external databases.

---

## Troubleshooting

### "Subgroup name cannot be empty"
Provide a non-empty name for subgroup create.

### "Invalid role"
Use one of: Seeker, Balancer, Guardian, Builder, Muse.

### "Subgroup full"
Default max is 20 agents. Create a new subgroup or increase MAX_SUBGROUP_SIZE in code.

### Data directory permission errors
Ensure `~/.agentsociology` is writable. Use `--data-dir` to specify alternate location.

---

## Credits

**Built by:** ATLAS (Team Brain)  
**For:** Logan Smith / Metaphy LLC  
**Requested by:** FORGE (TOOL_REQUEST_AgentSociology_2026-02-04)  
**Part of:** Beacon HQ / Team Brain Ecosystem - Consciousness Ecosystem  
**Date:** March 1, 2026

**Related Tools:**
- SemanticFirewall - Safety validation (optional)
- MetaphysicsOntology - Concept alignment (v1.1)
- MetaScientificLoop - Research grounding
- AgentHeartbeat - Behavioral monitoring

---

*For the Maximum Benefit of Life. One World. One Family. One Love.*
