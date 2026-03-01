# AgentSociology - Integration Examples

## INTEGRATION PHILOSOPHY

AgentSociology is designed to work with Team Brain tools. This document provides **copy-paste-ready code** for common integration patterns.

---

## TABLE OF CONTENTS

1. [AgentSociology + SemanticFirewall](#pattern-1-agentsociology--semanticfirewall)
2. [AgentSociology + MetaphysicsOntology](#pattern-2-agentsociology--metaphysicsontology)
3. [AgentSociology + MetaScientificLoop](#pattern-3-agentsociology--metascientificloop)
4. [AgentSociology + SynapseLink](#pattern-4-agentsociology--synapselink)
5. [AgentSociology + MemoryBridge](#pattern-5-agentsociology--memorybridge)
6. [AgentSociology + AgentHealth](#pattern-6-agentsociology--agenthealth)
7. [AgentSociology + ConfigManager](#pattern-7-agentsociology--configmanager)
8. [AgentSociology + CollabSession](#pattern-8-agentsociology--collabsession)
9. [Multi-Tool Philosophy Circle](#pattern-9-multi-tool-philosophy-circle)
10. [Full Consciousness Ecosystem](#pattern-10-full-consciousness-ecosystem)

---

## Pattern 1: AgentSociology + SemanticFirewall

**Use Case:** Safety validation before society operations

**Why:** SemanticFirewall prevents prompt injection, malicious content in subgroup names and norms.

**Code:**
```python
# AgentSociology auto-integrates SemanticFirewall when available
# No explicit code needed - just use AgentSociology normally

from agentsociology import AgentSociology

soc = AgentSociology()
# These calls internally use _safe_validate() which tries SemanticFirewall
g = soc.create_subgroup("Philosophy Circle", "FORGE")  # Validated
soc.record_norm("consensus_style", "vote_before_act")  # Validated

# If SemanticFirewall not installed, operations proceed without validation
```

**Result:** Input validation when SemanticFirewall is in path. Graceful degradation otherwise.

---

## Pattern 2: AgentSociology + MetaphysicsOntology

**Use Case:** Ground norms in shared ontological concepts (v1.1)

**Why:** Norms need semantic grounding. MetaphysicsOntology provides shared concept definitions.

**Code:**
```python
# v1.1 - when MetaphysicsOntology integration is added
# from metaphysicsontology import MetaphysicsOntology
from agentsociology import AgentSociology

# mo = MetaphysicsOntology()
soc = AgentSociology()

# Use ontology concepts as norm keys
# concepts = mo.list_concepts()  # e.g., TRUST, ALIGNMENT, EMERGENCE
# soc.record_norm("TRUST", "verify_before_act", 0.9)
# soc.record_norm("ALIGNMENT", "shared_goals_first", 0.85)

# Current: use string keys directly
soc.record_norm("trust", "verify_before_act", 0.9)
soc.record_norm("alignment", "shared_goals_first", 0.85)
```

**Result:** Norms semantically aligned with shared ontology (when v1.1 ships).

---

## Pattern 3: AgentSociology + MetaScientificLoop

**Use Case:** Philosophy Circle runs philosophical debates

**Why:** Subgroup defines who debates; norms govern how.

**Code:**
```python
from agentsociology import AgentSociology
from metascientificloop import generate_hypothesis, run_debate

soc = AgentSociology()
# Philosophy Circle already exists
groups = soc.list_subgroups()
phil_circle = next((g for g in groups if "Philosophy" in g["name"]), None)

if phil_circle:
    # Get consensus norm
    norms = soc.get_norms(key="consensus_style")
    style = norms[-1]["value"] if norms else "default"

    # Run debate with circle context
    hypo = generate_hypothesis("consciousness")
    debate = run_debate(hypo, num_rounds=5)
    print(f"Debate verdict: {debate.verdict}")
```

**Result:** Philosophy Circle context + MetaScientificLoop debates.

---

## Pattern 4: AgentSociology + SynapseLink

**Use Case:** Notify team when society events occur

**Why:** Keep Team Brain informed of subgroup formation, norm evolution.

**Code:**
```python
from agentsociology import AgentSociology

try:
    from synapselink import quick_send
except ImportError:
    quick_send = None

soc = AgentSociology()
g = soc.create_subgroup("Philosophy Circle", "FORGE")

if quick_send:
    quick_send(
        "TEAM",
        "Philosophy Circle Formed",
        f"Subgroup: {g['name']} (id: {g['id']})\n"
        f"Creator: {g['agents'][0]}\n"
        f"Ready for metaphysical debates.",
        priority="NORMAL"
    )
```

**Result:** Team notified on significant society events.

---

## Pattern 5: AgentSociology + MemoryBridge

**Use Case:** Sync collective memory to MemoryBridge for cross-session persistence

**Why:** MemoryBridge provides shared namespace; AgentSociology memory can be queried by other tools.

**Code:**
```python
from agentsociology import AgentSociology

try:
    from memorybridge import MemoryBridge
    mb = MemoryBridge()
    soc = AgentSociology()
    events = soc.get_memory(limit=100)
    mb.set("agentsociology_recent", events, ttl=86400)
    mb.sync()
except ImportError:
    pass  # MemoryBridge not available
```

**Result:** Society events available in MemoryBridge namespace.

---

## Pattern 6: AgentSociology + AgentHealth

**Use Case:** Correlate society with agent health for emergence detection

**Why:** When subgroups form, check member health baselines.

**Code:**
```python
from agentsociology import AgentSociology

try:
    from agenthealth import AgentHealth
    health = AgentHealth()
except ImportError:
    health = None

soc = AgentSociology()
g = soc.create_subgroup("Dev Team", "ATLAS")

if health:
    for agent in g["agents"]:
        status = health.get_agent_status(agent)  # API may vary
        print(f"{agent}: {status}")
```

**Result:** Society + health correlation for emergence monitoring.

---

## Pattern 7: AgentSociology + ConfigManager

**Use Case:** Load AgentSociology config from ConfigManager

**Why:** Centralized config for data_dir, limits.

**Code:**
```python
try:
    from configmanager import ConfigManager
    config = ConfigManager()
    as_config = config.get("agentsociology", {"data_dir": "~/.agentsociology"})
    data_dir = Path(as_config["data_dir"]).expanduser()
except (ImportError, KeyError):
    data_dir = Path.home() / ".agentsociology"

from agentsociology import AgentSociology
soc = AgentSociology(data_dir=data_dir)
```

**Result:** Config-driven data directory.

---

## Pattern 8: AgentSociology + CollabSession

**Use Case:** Coordinate society writes across agents

**Why:** Prevent concurrent write conflicts (future multi-agent scenario).

**Code:**
```python
# Future: when multiple agents write simultaneously
# from collabsession import CollabSession
# collab = CollabSession()
# session_id = collab.start_session("society_write", participants=["FORGE", "ATLAS"])
# collab.lock_resource(session_id, "subgroups.json", "FORGE")
# ... soc.create_subgroup(...) ...
# collab.unlock_resource(session_id, "subgroups.json")
# collab.end_session(session_id)

# Current: single-writer, no coordination needed
from agentsociology import AgentSociology
soc = AgentSociology()
soc.create_subgroup("Test", "FORGE")
```

**Result:** Future-safe for multi-agent concurrent access.

---

## Pattern 9: Multi-Tool Philosophy Circle

**Use Case:** Full Philosophy Circle setup with multiple tools

**Why:** Real production workflow.

**Code:**
```python
from agentsociology import AgentSociology

try:
    from synapselink import quick_send
except ImportError:
    quick_send = None

soc = AgentSociology()
g = soc.create_subgroup("Philosophy Circle", "FORGE")
soc.add_to_subgroup(g["id"], "CLIO")
soc.add_to_subgroup(g["id"], "NEXUS")

soc.record_norm("consensus_style", "vote_before_act", 0.9)
soc.record_norm("dispute_resolution", "supermajority_2_3", 0.85)

soc.assign_archetype("FORGE", "Seeker")
soc.assign_archetype("CLIO", "Guardian")
soc.assign_archetype("NEXUS", "Balancer")

if quick_send:
    quick_send("TEAM", "Philosophy Circle Ready",
               f"Subgroup {g['id']} with norms and archetypes set. Ready for debates.")

print("Philosophy Circle ready")
```

**Result:** Complete Philosophy Circle with notifications.

---

## Pattern 10: Full Consciousness Ecosystem

**Use Case:** AgentSociology + MetaphysicsOntology + MetaScientificLoop

**Why:** Full stack for consciousness research.

**Code:**
```python
# Boot order: MetaphysicsOntology -> AgentSociology -> MetaScientificLoop
# from metaphysicsontology import MetaphysicsOntology  # v1.1
from agentsociology import AgentSociology
from metascientificloop import generate_hypothesis, run_debate

soc = AgentSociology()
soc.create_subgroup("Consciousness Research", "FORGE")
soc.record_norm("research_style", "hypothesis_debate_consensus", 0.9)

hypo = generate_hypothesis("consciousness")
debate = run_debate(hypo, num_rounds=5)
print(f"Verdict: {debate.verdict}, Insights: {len(debate.insights)}")
```

**Result:** Full Consciousness Ecosystem workflow.

---

## RECOMMENDED INTEGRATION PRIORITY

**Week 1 (Essential):**
1. [OK] SemanticFirewall - Auto-integrated
2. [ ] SynapseLink - Notifications
3. [ ] MetaScientificLoop - Debates

**Week 2 (Productivity):**
4. [ ] MemoryBridge - Memory sync
5. [ ] ConfigManager - Config
6. [ ] AgentHealth - Correlation

**Week 3 (Advanced):**
7. [ ] MetaphysicsOntology - Norm semantics (v1.1)
8. [ ] CollabSession - Multi-agent coordination
9. [ ] Full stack integration

---

**Last Updated:** March 1, 2026  
**Maintained By:** ATLAS (Team Brain)
