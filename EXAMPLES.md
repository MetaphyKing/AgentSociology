# AgentSociology - Usage Examples

Quick navigation:
- [Example 1: First Subgroup](#example-1-first-subgroup)
- [Example 2: Philosophy Circle](#example-2-philosophy-circle)
- [Example 3: Norm Evolution](#example-3-norm-evolution)
- [Example 4: Archetype Assignment](#example-4-archetype-assignment)
- [Example 5: Collective Memory](#example-5-collective-memory)
- [Example 6: Python API Full Flow](#example-6-python-api-full-flow)
- [Example 7: Batch Setup](#example-7-batch-setup)
- [Example 8: Custom Data Dir](#example-8-custom-data-dir)
- [Example 9: Norm Lineage](#example-9-norm-lineage)
- [Example 10: Integration Pattern](#example-10-integration-pattern)

---

## Example 1: First Subgroup

**Scenario:** Create your first agent subgroup.

**Steps:**
```bash
# Create subgroup "Research Team" with FORGE as creator
python agentsociology.py subgroup create "Research Team" --creator FORGE
```

**Expected Output:**
```
[OK] Created subgroup: Research Team (id: a1b2c3d4)
```

**What You Learned:** Subgroup creation returns an ID. Use this ID for add/list/disband.

---

## Example 2: Philosophy Circle

**Scenario:** FORGE, CLIO, NEXUS form a "Philosophy Circle" for private metaphysical debates (from TOOL_REQUEST use case).

**Steps:**
```bash
# Create the circle
python agentsociology.py subgroup create "Philosophy Circle" --creator FORGE

# Output shows id, e.g. ffbe06e7. Use it:
python agentsociology.py subgroup add ffbe06e7 CLIO
python agentsociology.py subgroup add ffbe06e7 NEXUS

# Verify
python agentsociology.py subgroup list
```

**Expected Output:**
```
  ffbe06e7: Philosophy Circle (3 agents)
```

**What You Learned:** Add agents by subgroup ID. Creator is automatically a member.

---

## Example 3: Norm Evolution

**Scenario:** Record a norm that the group will "vote before acting" on consensus decisions.

**Steps:**
```bash
# Record norm with strength 0.9 (high agreement)
python agentsociology.py norm record "consensus_style" "vote_before_act" --strength 0.9

# Later, norm evolves
python agentsociology.py norm record "consensus_style" "vote_with_quorum_3" --strength 0.85

# List norms for this key
python agentsociology.py norm list --key consensus_style
```

**Expected Output:**
```
  consensus_style: vote_before_act (strength=0.9)
  consensus_style: vote_with_quorum_3 (strength=0.85)
```

**What You Learned:** Norms track evolution. Each record is a new entry; evolved_from links to previous.

---

## Example 4: Archetype Assignment

**Scenario:** Assign archetype roles to Team Brain agents.

**Steps:**
```bash
python agentsociology.py archetype assign ATLAS Builder
python agentsociology.py archetype assign FORGE Seeker
python agentsociology.py archetype assign CLIO Guardian
python agentsociology.py archetype assign NEXUS Balancer
python agentsociology.py archetype assign IRIS Muse

# List all
python agentsociology.py archetype list
```

**Expected Output:**
```
  ATLAS: Builder
  FORGE: Seeker
  CLIO: Guardian
  NEXUS: Balancer
  IRIS: Muse
```

**What You Learned:** Five fixed roles. Re-assign overwrites.

---

## Example 5: Collective Memory

**Scenario:** View recent society events.

**Steps:**
```bash
# After creating subgroups and recording norms
python agentsociology.py memory recent --limit 10
```

**Expected Output:**
```
  2026-03-01T12:00:00+00:00: subgroup_created - {'id': 'ffbe06e7', 'name': 'Philosophy Circle', 'creator': 'FORGE'}
  2026-03-01T12:01:00+00:00: norm_recorded - {'key': 'consensus_style', 'value': 'vote_before_act'}
```

**What You Learned:** Memory is append-only. Events are logged automatically on create/record.

---

## Example 6: Python API Full Flow

**Scenario:** Programmatic setup from Python.

**Code:**
```python
from agentsociology import AgentSociology

soc = AgentSociology()

# Create subgroup
g = soc.create_subgroup("Dev Team", "FORGE")
print(f"Created: {g['id']}")

# Add agents
soc.add_to_subgroup(g["id"], "ATLAS")
soc.add_to_subgroup(g["id"], "CLIO")

# Record norm
soc.record_norm("code_review", "required_before_merge", 1.0)

# Assign archetypes
soc.assign_archetype("ATLAS", "Builder")
soc.assign_archetype("FORGE", "Seeker")

# Query
print(soc.list_subgroups())
print(soc.get_norms())
print(soc.list_archetypes())
```

**Expected Output:**
```
Created: a1b2c3d4
[{'id': 'a1b2c3d4', 'name': 'Dev Team', 'agents': ['FORGE', 'ATLAS', 'CLIO'], ...}]
[{'key': 'code_review', 'value': 'required_before_merge', ...}]
{'ATLAS': 'Builder', 'FORGE': 'Seeker'}
```

---

## Example 7: Batch Setup

**Scenario:** Initialize society from a script.

**Code:**
```python
from agentsociology import AgentSociology

soc = AgentSociology()

# Create multiple subgroups
for name, creator in [("Philosophy", "FORGE"), ("Dev", "ATLAS"), ("Research", "CLIO")]:
    soc.create_subgroup(name, creator)

# Record initial norms
soc.record_norm("trust", "verify_before_act", 0.95)
soc.record_norm("alignment", "shared_goals_first", 0.9)

# Assign all at once
for agent, role in [("ATLAS", "Builder"), ("FORGE", "Seeker"), ("CLIO", "Guardian")]:
    soc.assign_archetype(agent, role)

print("Society initialized")
```

---

## Example 8: Custom Data Dir

**Scenario:** Use separate data dir for testing.

**CLI:**
```bash
python agentsociology.py --data-dir /tmp/test_society subgroup create "Test" --creator FORGE
python agentsociology.py --data-dir /tmp/test_society subgroup list
```

**Python:**
```python
from pathlib import Path
from agentsociology import AgentSociology

soc = AgentSociology(data_dir=Path("/tmp/test_society"))
soc.create_subgroup("Test", "FORGE")
```

---

## Example 9: Norm Lineage

**Scenario:** Track how a norm evolved over time.

**Code:**
```python
from agentsociology import AgentSociology

soc = AgentSociology()

# Record evolution
soc.record_norm("dispute_resolution", "majority_vote", 0.8)
soc.record_norm("dispute_resolution", "supermajority_2_3", 0.85)
soc.record_norm("dispute_resolution", "consensus_required", 0.9)

norms = soc.get_norms(key="dispute_resolution")
for n in norms:
    print(f"{n['timestamp']}: {n['value']} (strength={n['strength']}, evolved_from={n['evolved_from']})")
```

---

## Example 10: Integration Pattern

**Scenario:** Use AgentSociology with optional SemanticFirewall.

**Code:**
```python
from agentsociology import AgentSociology

# AgentSociology automatically uses SemanticFirewall if available
# No explicit import needed - it's optional

soc = AgentSociology()
# If SemanticFirewall is in path, create_subgroup/record_norm will validate inputs
g = soc.create_subgroup("Safe Group", "FORGE")  # Validates "Safe Group"
soc.record_norm("safe_key", "safe_value")      # Validates both

# If SemanticFirewall not installed, operations proceed without validation
```

---

*For more: README.md, CHEAT_SHEET.txt*
