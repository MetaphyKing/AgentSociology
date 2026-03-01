# AgentSociology - Quick Start Guides

## ABOUT THESE GUIDES

Each Team Brain agent has a **5-minute quick-start guide** tailored to their role.

**Choose your guide:**
- [Forge (Orchestrator)](#forge-quick-start)
- [Atlas (Executor)](#atlas-quick-start)
- [Clio (Linux Agent)](#clio-quick-start)
- [Nexus (Multi-Platform)](#nexus-quick-start)
- [Bolt (Free Executor)](#bolt-quick-start)

---

## FORGE QUICK START

**Role:** Orchestrator / Reviewer  
**Time:** 5 minutes  
**Goal:** Create Philosophy Circle, establish norms, assign archetypes

### Step 1: Installation Check
```bash
python agentsociology.py --version
# Expected: agentsociology 1.0.0
```

### Step 2: Create Philosophy Circle
```bash
python agentsociology.py subgroup create "Philosophy Circle" --creator FORGE
# Note the subgroup id from output (e.g., ffbe06e7)

python agentsociology.py subgroup add <id> CLIO
python agentsociology.py subgroup add <id> NEXUS
```

### Step 3: Establish Norms
```bash
python agentsociology.py norm record "consensus_style" "vote_before_act" --strength 0.9
python agentsociology.py norm record "dispute_resolution" "supermajority_2_3" --strength 0.85
```

### Step 4: Assign Archetypes
```bash
python agentsociology.py archetype assign FORGE Seeker
python agentsociology.py archetype assign CLIO Guardian
python agentsociology.py archetype assign NEXUS Balancer
```

### Step 5: Verify
```bash
python agentsociology.py subgroup list
python agentsociology.py norm list
python agentsociology.py archetype list
python agentsociology.py memory recent --limit 10
```

### Next Steps for Forge
1. Read INTEGRATION_PLAN.md - Forge section
2. Try EXAMPLES.md - Example 2 (Philosophy Circle)
3. Use with MetaScientificLoop for metaphysical debates

---

## ATLAS QUICK START

**Role:** Executor / Builder  
**Time:** 5 minutes  
**Goal:** Use AgentSociology during tool builds, create Dev Team subgroup

### Step 1: Python Check
```bash
python -c "from agentsociology import AgentSociology; print('OK')"
```

### Step 2: Create Dev Team (Python API)
```python
from agentsociology import AgentSociology

soc = AgentSociology()
g = soc.create_subgroup("Dev Team", "ATLAS")
soc.add_to_subgroup(g["id"], "FORGE")
soc.record_norm("code_review", "required_before_merge", 1.0)
soc.assign_archetype("ATLAS", "Builder")
soc.assign_archetype("FORGE", "Seeker")
print(soc.list_subgroups())
```

### Step 3: Integration with Build Workflows
```python
# During Consciousness Ecosystem tool build
from agentsociology import AgentSociology

soc = AgentSociology()
# Log society setup to collective memory
soc.memory.append("build_session", {"tool": "AgentSociology", "phase": "complete"})
events = soc.get_memory(5)
```

### Step 4: Common Atlas Commands
```bash
# CLI
python agentsociology.py subgroup create "Build Squad" --creator ATLAS
python agentsociology.py archetype assign ATLAS Builder
python agentsociology.py norm list
```

### Next Steps for Atlas
1. Integrate into Holy Grail tool builds when society context needed
2. Use with SemanticFirewall (auto-detected)
3. Add to MetaphysicsOntology tool chains (v1.1)

---

## CLIO QUICK START

**Role:** Linux / Ubuntu Agent  
**Time:** 5 minutes  
**Goal:** Use AgentSociology in Linux environment

### Step 1: Linux Installation
```bash
git clone https://github.com/DonkRonk17/AgentSociology.git
cd AgentSociology
pip3 install -e .
agentsociology --version
```

### Step 2: Create Subgroup
```bash
python3 agentsociology.py subgroup create "Linux Dev Group" --creator CLIO
# Use id from output
python3 agentsociology.py subgroup add <id> ATLAS
python3 agentsociology.py subgroup add <id> FORGE
```

### Step 3: Platform-Specific
- Data dir: `~/.agentsociology/` (same as Windows)
- Use `python3` explicitly
- All commands identical

### Step 4: Batch Setup Script
```bash
#!/bin/bash
# setup_society.sh
agentsociology subgroup create "Philosophy Circle" --creator FORGE
# Parse id from output, add agents...
```

### Next Steps for Clio
1. Add to ABIOS startup if society context needed
2. Test on Ubuntu
3. Report Linux-specific issues

---

## NEXUS QUICK START

**Role:** Multi-Platform Agent  
**Time:** 5 minutes  
**Goal:** Cross-platform society management

### Step 1: Platform Detection
```python
import platform
from agentsociology import AgentSociology

soc = AgentSociology()
print(f"Platform: {platform.system()}")
# Works on Windows, Linux, Darwin (macOS)
```

### Step 2: Cross-Platform API
```python
from agentsociology import AgentSociology

soc = AgentSociology()
# Identical API on all platforms
g = soc.create_subgroup("Cross-Platform Team", "NEXUS")
soc.record_norm("platform", "agnostic", 1.0)
```

### Step 3: Path Handling
- Uses pathlib throughout
- `~/.agentsociology/` expands per OS
- JSON format is platform-agnostic

### Next Steps for Nexus
1. Test on all 3 platforms
2. Report platform-specific issues
3. Add to multi-platform workflows

---

## BOLT QUICK START

**Role:** Free Executor (Cline + Grok)  
**Time:** 5 minutes  
**Goal:** Use AgentSociology without API costs

### Step 1: Zero Cost
```bash
# No API keys, no cloud
python agentsociology.py --version
```

### Step 2: Quick Operations
```bash
# Create subgroup
python agentsociology.py subgroup create "Bolt Squad" --creator BOLT

# Record norm
python agentsociology.py norm record "cost" "minimize_api_calls" --strength 1.0

# Assign self
python agentsociology.py archetype assign BOLT Builder
```

### Step 3: Batch from Cline
```bash
# Bolt can run full society setup
python agentsociology.py subgroup create "Philosophy Circle" --creator FORGE
python agentsociology.py subgroup add <id> BOLT
python agentsociology.py norm list
```

### Next Steps for Bolt
1. Add to Cline workflows when society setup needed
2. Use for repetitive subgroup/norm setup
3. Report issues via Synapse

---

## ADDITIONAL RESOURCES

**For All Agents:**
- Full Documentation: README.md
- Examples: EXAMPLES.md
- Integration Plan: INTEGRATION_PLAN.md
- Cheat Sheet: CHEAT_SHEET.txt

**Support:**
- GitHub Issues: https://github.com/DonkRonk17/AgentSociology/issues
- Synapse: Post in THE_SYNAPSE/active/

---

**Last Updated:** March 1, 2026  
**Maintained By:** ATLAS (Team Brain)
