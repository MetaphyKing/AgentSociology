# AgentSociology - Integration Plan

## INTEGRATION GOALS

This document outlines how AgentSociology integrates with:
1. Team Brain agents (Forge, Atlas, Clio, Nexus, Bolt)
2. Existing Team Brain tools (SemanticFirewall, MetaphysicsOntology, MemoryBridge)
3. BCH (Beacon Command Hub) - if applicable
4. Logan's Consciousness Ecosystem workflows

---

## BCH INTEGRATION

### Overview
AgentSociology is not currently integrated with BCH WebSocket commands. It is a standalone society infrastructure tool. Future integration could enable:
- `@society subgroup create "Philosophy Circle"` - Create subgroup from BCH chat
- `@society norm record key value` - Record norm via BCH
- `@society archetype assign ATLAS Builder` - Assign roles from BCH

### BCH Commands (Potential)
```
@society subgroup create "Name" --creator FORGE
@society subgroup add <id> ATLAS
@society norm record consensus_style vote_before_act
@society archetype list
```

### Implementation Steps (Future)
1. Add AgentSociology to BCH Python path
2. Create command handlers for subgroup, norm, archetype, memory
3. Gate operations with SemanticFirewall when available
4. Update BCH documentation

### Current Status
Standalone tool. Use via CLI or Python API.

---

## AI AGENT INTEGRATION

### Integration Matrix

| Agent | Use Case | Integration Method | Priority |
|-------|----------|-------------------|----------|
| **Forge** | Create Philosophy Circle, establish norms, assign archetypes | Python API + CLI | HIGH |
| **Atlas** | Build society during tool creation, integrate with Consciousness tools | Python API + CLI | HIGH |
| **Clio** | Society setup on Linux, batch archetype assignment | CLI | MEDIUM |
| **Nexus** | Cross-platform society management | Python API | MEDIUM |
| **Bolt** | Quick subgroup creation, norm recording | CLI | MEDIUM |

### Agent-Specific Workflows

#### Forge (Orchestrator / Reviewer)
**Primary Use Case:** Create and orchestrate agent subgroups (e.g., Philosophy Circle), establish consensus norms, assign archetype roles for research sessions.

**Integration Steps:**
1. Import AgentSociology when designing Consciousness Ecosystem sessions
2. Use create_subgroup() to form Philosophy Circle with FORGE, CLIO, NEXUS
3. Use record_norm() to establish consensus_style, dispute_resolution norms
4. Use assign_archetype() to align agents to Seeker, Balancer, Guardian, Builder, Muse
5. Query get_memory() for audit trail of society events

**Example Workflow:**
```python
from agentsociology import AgentSociology
from synapselink import quick_send  # optional

def forge_philosophy_circle():
    soc = AgentSociology()
    g = soc.create_subgroup("Philosophy Circle", "FORGE")
    soc.add_to_subgroup(g["id"], "CLIO")
    soc.add_to_subgroup(g["id"], "NEXUS")
    soc.record_norm("consensus_style", "vote_before_act", 0.9)
    soc.assign_archetype("FORGE", "Seeker")
    soc.assign_archetype("CLIO", "Guardian")
    soc.assign_archetype("NEXUS", "Balancer")
    quick_send("TEAM", "Philosophy Circle Formed", f"Subgroup {g['id']} ready for metaphysical debates")
    return g
```

#### Atlas (Executor / Builder)
**Primary Use Case:** Build society infrastructure during Consciousness Ecosystem tool development, integrate with MetaphysicsOntology, SemanticFirewall.

**Integration Steps:**
1. Use AgentSociology when building tools that need agent coordination
2. Create subgroups for tool-specific agent teams (e.g., Dev Team)
3. Record norms for code_review, consensus_style
4. Assign Builder archetype to self (ATLAS)
5. Use get_memory() for build session audit

**Example Workflow:**
```python
from agentsociology import AgentSociology

def atlas_build_society():
    soc = AgentSociology()
    g = soc.create_subgroup("Dev Team", "ATLAS")
    soc.add_to_subgroup(g["id"], "FORGE")
    soc.record_norm("code_review", "required_before_merge", 1.0)
    soc.assign_archetype("ATLAS", "Builder")
    soc.assign_archetype("FORGE", "Seeker")
    return soc.list_subgroups()
```

#### Clio (Linux / Ubuntu Agent)
**Primary Use Case:** Society management in Linux environment, batch subgroup/norm setup.

**Platform Considerations:**
- AgentSociology is stdlib-only, runs identically on Linux
- Use python3: `python3 agentsociology.py`
- Data: `~/.agentsociology/`

**Example:**
```bash
# Create Philosophy Circle
python3 agentsociology.py subgroup create "Philosophy Circle" --creator FORGE
# Get id from output, then:
python3 agentsociology.py subgroup add <id> CLIO
python3 agentsociology.py subgroup add <id> NEXUS

# Record norms
python3 agentsociology.py norm record "trust" "verify_before_act" --strength 0.95
python3 agentsociology.py archetype assign ATLAS Builder
```

#### Nexus (Multi-Platform Agent)
**Primary Use Case:** Cross-platform society operations.

**Cross-Platform Notes:**
- Zero dependencies = identical behavior everywhere
- Path handling uses pathlib
- JSON storage is platform-agnostic

#### Bolt (Cline / Free Executor)
**Primary Use Case:** Society operations without API costs.

**Cost Considerations:**
- No API keys, no cloud
- Local JSON only
- Instant execution

---

## INTEGRATION WITH OTHER TEAM BRAIN TOOLS

### With SemanticFirewall (CRITICAL)
**Safety Use Case:** SemanticFirewall validates subgroup names and norm content before write. Prevents prompt injection, malicious content in society data.

**Integration Pattern:**
```python
# AgentSociology auto-imports SemanticFirewall when available
# No explicit code needed - _safe_validate() handles it
from agentsociology import AgentSociology
soc = AgentSociology()
# create_subgroup/record_norm call _safe_validate internally
soc.create_subgroup("Safe Name", "FORGE")  # Validated
soc.record_norm("key", "value")           # Validated
```

### With MetaphysicsOntology (v1.1)
**Conceptual Alignment Use Case:** Norms can be grounded in shared ontological concepts. Align norm keys to MetaphysicsOntology concepts (TRUST, ALIGNMENT, EMERGENCE).

**Integration Pattern (Future):**
```python
from metaphysicsontology import MetaphysicsOntology
from agentsociology import AgentSociology

mo = MetaphysicsOntology()
soc = AgentSociology()
# Verify alignment before recording norms
concepts = mo.list_concepts()
soc.record_norm("TRUST", "verify_before_act", 0.9)  # TRUST from ontology
```

### With MetaScientificLoop
**Research Grounding Use Case:** Philosophy Circle subgroup can run MetaScientificLoop debates. Norms govern how debates are conducted.

**Integration Pattern:**
```python
from agentsociology import AgentSociology
from metascientificloop import run_debate, generate_hypothesis

soc = AgentSociology()
norms = soc.get_norms(key="consensus_style")
# Use norm to configure debate (e.g., vote_before_act -> require votes)
hypo = generate_hypothesis("consciousness")
debate = run_debate(hypo, num_rounds=5)
```

### With MemoryBridge
**Persistence Use Case:** Optionally sync collective memory to MemoryBridge for cross-session persistence.

**Integration Pattern (Future):**
```python
from memorybridge import MemoryBridge
from agentsociology import AgentSociology

mb = MemoryBridge()
soc = AgentSociology()
events = soc.get_memory(limit=100)
mb.set("agentsociology_recent", events, ttl=86400)
```

### With AgentHeartbeat
**Behavioral Correlation Use Case:** Correlate society events with agent heartbeat data for emergence detection.

**Integration Pattern (Future):**
```python
from agentheartbeat import AgentHeartbeat
from agentsociology import AgentSociology

heartbeat = AgentHeartbeat()
soc = AgentSociology()
# When subgroup forms, check heartbeat baselines for members
g = soc.create_subgroup("Test", "FORGE")
for agent in g["agents"]:
    baseline = heartbeat.get_baseline(agent)
```

---

## ADOPTION ROADMAP

### Phase 1: Core Adoption (Week 1)
**Goal:** All agents aware and can use basic features

**Steps:**
1. [OK] Tool deployed to GitHub
2. [ ] Quick-start guides sent via Synapse
3. [ ] Each agent tests: create subgroup, record norm, assign archetype
4. [ ] Feedback collected

### Phase 2: Integration (Week 2-3)
**Goal:** Integrated into Consciousness Ecosystem workflows

**Steps:**
1. [ ] Philosophy Circle created by FORGE
2. [ ] Norms established for consensus_style, dispute_resolution
3. [ ] Archetypes assigned to all 5 agents
4. [ ] MetaScientificLoop + AgentSociology used together

### Phase 3: Optimization (Week 4+)
**Goal:** MetaphysicsOntology alignment, SynapseLink notifications

**Steps:**
1. [ ] v1.1: MetaphysicsOntology integration for norm semantics
2. [ ] v1.1: SynapseLink notifications on society events
3. [ ] v1.1: MemoryBridge optional sync

---

## SUCCESS METRICS

**Adoption:**
- Number of agents using: Target 5 (all)
- Subgroups created: Target 2+ (Philosophy Circle, Dev Team)
- Norms recorded: Target 5+

**Quality:**
- All 24 tests passing
- Zero runtime dependencies
- SemanticFirewall integration when available

---

## TECHNICAL INTEGRATION DETAILS

### Import Paths
```python
# Standard import
from agentsociology import AgentSociology

# Component imports (for advanced use)
from agentsociology import (
    AgentSociology, SubgroupManager, NormTracker,
    ArchetypeRegistry, CollectiveMemory, ARCHETYPES
)
```

### Configuration Integration
**Data Dir:** `~/.agentsociology/` (default)

**Override:**
```python
soc = AgentSociology(data_dir=Path("/custom/path"))
```

**Shared Config with Other Tools (Future):**
```json
{
  "agentsociology": {
    "data_dir": "~/.agentsociology",
    "use_semantic_firewall": true,
    "max_subgroup_size": 20
  }
}
```

### Error Handling Integration
**Standard Exits:**
- 0: Success
- 1: Validation error, subgroup not found, or general error

**Exceptions:**
- ValueError: Empty name, invalid role, subgroup full
- File/IO errors: Handled internally with graceful fallback

### Logging Integration
**Current:** No external logging. Memory events provide audit trail.

**Future:** Optional logging to `~/.teambrain/logs/agentsociology.log`

---

## MAINTENANCE & SUPPORT

### Update Strategy
- Minor (v1.x): Bug fixes, small enhancements
- Major (v2.0): MLS channels, Alien Pattern Detector, full MetaphysicsOntology

### Support Channels
- GitHub Issues: Bug reports
- Synapse: Team Brain discussions
- Direct to ATLAS: Complex integration questions

### Known Limitations
- No encrypted private channels (MLS deferred)
- No real-time multi-agent coordination (single-writer JSON)
- MetaphysicsOntology alignment deferred to v1.1

---

**Last Updated:** March 1, 2026  
**Maintained By:** ATLAS (Team Brain)
