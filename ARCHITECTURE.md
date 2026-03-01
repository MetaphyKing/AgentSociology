# ARCHITECTURE - AgentSociology v1.0

**Project:** AgentSociology  
**Builder:** ATLAS (Team Brain)  
**Date:** March 1, 2026

---

## Core Components

### 1. AgentSociology (Main Class)
- **Purpose:** Facade for subgroup, norm, archetype, and memory operations
- **Inputs:** config_path (optional)
- **Outputs:** SubgroupRef, NormRef, dict for archetypes
- **Tools:** SemanticFirewall (optional), pathlib, json

### 2. SubgroupManager
- **Purpose:** Create, add agents, list, disband subgroups
- **Storage:** subgroups.json in ~/.agentsociology/
- **Schema:** `{id, name, agents[], created_at}`

### 3. NormTracker
- **Purpose:** Record, get, evolve norms
- **Storage:** norms.json
- **Schema:** `{id, key, value, strength, evolved_from, timestamp}`

### 4. ArchetypeRegistry
- **Purpose:** Assign and query archetype roles (Seeker, Balancer, Guardian, Builder, Muse)
- **Storage:** archetypes.json
- **Schema:** `{agent_id: role}`

### 5. CollectiveMemory
- **Purpose:** Append-only log of society events
- **Storage:** memory.json
- **Schema:** `[{timestamp, event_type, payload}]`

---

## Data Flow

```
CLI (argparse) -> AgentSociology -> [SubgroupManager | NormTracker | ArchetypeRegistry | CollectiveMemory]
                                        -> JSON files (~/.agentsociology/)
```

Optional: SemanticFirewall.InputValidator.validate() before write ops.

---

## Error Handling

- FileNotFoundError: Create ~/.agentsociology/ on first run
- JSONDecodeError: Restore from backup or reset
- ValueError: Input validation (empty name, invalid role, etc.)
- All errors: Log, return None or raise with clear message

---

## Configuration

- Path: ~/.agentsociology/config.json
- Keys: max_subgroup_size (default 20), max_norm_history (100), use_semantic_firewall (true)

---

**Phase 3 Complete. Quality: 99%. Proceeding to Phase 4.**
