#!/usr/bin/env python3
"""
AgentSociology - Emergent AI Society & Self-Organization Framework

Infrastructure for AI agents to self-organize into subgroups, develop norms,
assign archetype roles, and maintain collective memory. Enables emergent
agent society within Team Brain/BCH.

Components: Subgroup Formation, Norm Evolution Tracker, Archetype Role System,
Collective Memory Pool. Optional SemanticFirewall safety gate.

Author: ATLAS (Team Brain)
For: Logan Smith / Metaphy LLC
Version: 1.0
Date: March 1, 2026
License: MIT
"""

import argparse
import json
import sys
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

__version__ = "1.0.0"
__author__ = "ATLAS (Team Brain)"

ARCHETYPES = ["Seeker", "Balancer", "Guardian", "Builder", "Muse"]
DEFAULT_DATA_DIR = Path.home() / ".agentsociology"
MAX_SUBGROUP_SIZE = 20
MAX_NORM_HISTORY = 100


def _ensure_data_dir(data_dir: Path) -> None:
    """Ensure data directory exists."""
    data_dir.mkdir(parents=True, exist_ok=True)


def _load_json(path: Path, default: Any = None) -> Any:
    """Load JSON file, return default if not found or invalid."""
    if default is None:
        default = {}
    if not path.exists():
        return default
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return default


def _save_json(path: Path, data: Any) -> None:
    """Atomically save JSON."""
    _ensure_data_dir(path.parent)
    tmp = path.with_suffix(".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
    tmp.replace(path)


def _safe_validate(text: str) -> bool:
    """Optional SemanticFirewall validation. Returns True if safe or unavailable."""
    try:
        autoprojects = Path(__file__).parent.parent
        sys.path.insert(0, str(autoprojects))
        from semanticfirewall import InputValidator
        v = InputValidator(strict=False)
        r = v.validate(text, source="agentsociology")
        return r.get("valid", True) and r.get("severity") != "CRITICAL"
    except (ImportError, AttributeError):
        return True


class SubgroupManager:
    """Manage agent subgroups."""

    def __init__(self, data_dir: Path = DEFAULT_DATA_DIR):
        self.data_dir = data_dir
        self.path = data_dir / "subgroups.json"

    def _load(self) -> Dict:
        return _load_json(self.path, {"subgroups": [], "next_id": 1})

    def create(self, name: str, creator: str) -> Optional[Dict]:
        """Create a new subgroup. Returns subgroup dict or None."""
        if not name or not name.strip():
            raise ValueError("Subgroup name cannot be empty")
        if not _safe_validate(name):
            raise ValueError("Subgroup name failed safety validation")
        data = self._load()
        gid = str(uuid.uuid4())[:8]
        subgroup = {
            "id": gid,
            "name": name.strip(),
            "agents": [creator],
            "created_at": datetime.now(timezone.utc).isoformat(),
        }
        data["subgroups"].append(subgroup)
        _save_json(self.path, data)
        return subgroup

    def add_agent(self, subgroup_id: str, agent: str) -> Optional[Dict]:
        """Add agent to subgroup."""
        data = self._load()
        for g in data["subgroups"]:
            if g["id"] == subgroup_id:
                if len(g["agents"]) >= MAX_SUBGROUP_SIZE:
                    raise ValueError(f"Subgroup full (max {MAX_SUBGROUP_SIZE})")
                if agent in g["agents"]:
                    return g
                g["agents"].append(agent)
                _save_json(self.path, data)
                return g
        return None

    def list_subgroups(self) -> List[Dict]:
        """List all subgroups."""
        return self._load().get("subgroups", [])

    def disband(self, subgroup_id: str) -> bool:
        """Disband a subgroup."""
        data = self._load()
        orig = len(data["subgroups"])
        data["subgroups"] = [g for g in data["subgroups"] if g["id"] != subgroup_id]
        if len(data["subgroups"]) < orig:
            _save_json(self.path, data)
            return True
        return False


class NormTracker:
    """Track norm evolution."""

    def __init__(self, data_dir: Path = DEFAULT_DATA_DIR):
        self.data_dir = data_dir
        self.path = data_dir / "norms.json"

    def _load(self) -> Dict:
        return _load_json(self.path, {"norms": []})

    def record(self, key: str, value: str, strength: float = 1.0) -> Dict:
        """Record a new norm or evolution."""
        if not key or not key.strip():
            raise ValueError("Norm key cannot be empty")
        if not _safe_validate(key) or not _safe_validate(value):
            raise ValueError("Norm content failed safety validation")
        data = self._load()
        norms = data.get("norms", [])
        prev = next((n for n in norms if n["key"] == key), None)
        nid = str(uuid.uuid4())[:8]
        norm = {
            "id": nid,
            "key": key.strip(),
            "value": value.strip(),
            "strength": max(0.0, min(1.0, float(strength))),
            "evolved_from": prev["id"] if prev else None,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
        norms.append(norm)
        if len(norms) > MAX_NORM_HISTORY:
            norms = norms[-MAX_NORM_HISTORY:]
        data["norms"] = norms
        _save_json(self.path, data)
        return norm

    def get_norms(self, key: Optional[str] = None) -> List[Dict]:
        """Get norms, optionally filtered by key."""
        norms = self._load().get("norms", [])
        if key:
            norms = [n for n in norms if n["key"] == key]
        return norms


class ArchetypeRegistry:
    """Assign and query archetype roles."""

    def __init__(self, data_dir: Path = DEFAULT_DATA_DIR):
        self.data_dir = data_dir
        self.path = data_dir / "archetypes.json"

    def _load(self) -> Dict:
        return _load_json(self.path, {"assignments": {}})

    def assign(self, agent_id: str, role: str) -> bool:
        """Assign archetype role to agent."""
        if role not in ARCHETYPES:
            raise ValueError(f"Invalid role. Must be one of: {ARCHETYPES}")
        data = self._load()
        data["assignments"][agent_id] = role
        _save_json(self.path, data)
        return True

    def get_role(self, agent_id: str) -> Optional[str]:
        """Get agent's role."""
        return self._load()["assignments"].get(agent_id)

    def list_assignments(self) -> Dict[str, str]:
        """List all role assignments."""
        return dict(self._load()["assignments"])


class CollectiveMemory:
    """Append-only collective memory log."""

    def __init__(self, data_dir: Path = DEFAULT_DATA_DIR):
        self.data_dir = data_dir
        self.path = data_dir / "memory.json"

    def _load(self) -> Dict:
        return _load_json(self.path, {"events": []})

    def append(self, event_type: str, payload: Dict) -> Dict:
        """Append event to collective memory."""
        events = self._load().get("events", [])
        evt = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "event_type": event_type,
            "payload": payload,
        }
        events.append(evt)
        _save_json(self.path, {"events": events})
        return evt

    def get_recent(self, limit: int = 50) -> List[Dict]:
        """Get most recent events."""
        events = self._load().get("events", [])
        return events[-limit:]


class AgentSociology:
    """Main API for agent society operations."""

    def __init__(self, data_dir: Optional[Path] = None):
        self.data_dir = Path(data_dir) if data_dir else DEFAULT_DATA_DIR
        _ensure_data_dir(self.data_dir)
        self.subgroups = SubgroupManager(self.data_dir)
        self.norms = NormTracker(self.data_dir)
        self.archetypes = ArchetypeRegistry(self.data_dir)
        self.memory = CollectiveMemory(self.data_dir)

    def create_subgroup(self, name: str, creator: str) -> Optional[Dict]:
        """Create subgroup and log to memory."""
        g = self.subgroups.create(name, creator)
        if g:
            self.memory.append("subgroup_created", {"id": g["id"], "name": name, "creator": creator})
        return g

    def add_to_subgroup(self, subgroup_id: str, agent: str) -> Optional[Dict]:
        """Add agent to subgroup."""
        return self.subgroups.add_agent(subgroup_id, agent)

    def list_subgroups(self) -> List[Dict]:
        """List all subgroups."""
        return self.subgroups.list_subgroups()

    def disband_subgroup(self, subgroup_id: str) -> bool:
        """Disband subgroup."""
        return self.subgroups.disband(subgroup_id)

    def record_norm(self, key: str, value: str, strength: float = 1.0) -> Dict:
        """Record norm evolution."""
        n = self.norms.record(key, value, strength)
        self.memory.append("norm_recorded", {"key": key, "value": value})
        return n

    def get_norms(self, key: Optional[str] = None) -> List[Dict]:
        """Get norms."""
        return self.norms.get_norms(key)

    def assign_archetype(self, agent_id: str, role: str) -> bool:
        """Assign archetype to agent."""
        return self.archetypes.assign(agent_id, role)

    def get_archetype(self, agent_id: str) -> Optional[str]:
        """Get agent archetype."""
        return self.archetypes.get_role(agent_id)

    def list_archetypes(self) -> Dict[str, str]:
        """List all archetype assignments."""
        return self.archetypes.list_assignments()

    def get_memory(self, limit: int = 50) -> List[Dict]:
        """Get recent collective memory events."""
        return self.memory.get_recent(limit)


def main() -> int:
    """CLI entry point."""
    parser = argparse.ArgumentParser(
        description="AgentSociology - Emergent AI Society Framework",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  agentsociology subgroup create "Philosophy Circle" --creator FORGE
  agentsociology subgroup add grp123 ATLAS
  agentsociology subgroup list
  agentsociology norm record "consensus_style" "vote_before_act" --strength 0.9
  agentsociology norm list
  agentsociology archetype assign ATLAS Builder
  agentsociology archetype list
  agentsociology memory recent --limit 10
        """,
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA_DIR, help="Data directory")
    sub = parser.add_subparsers(dest="cmd", required=True)

    # subgroup
    sg = sub.add_parser("subgroup", help="Subgroup operations")
    sga = sg.add_subparsers(dest="action", required=True)
    sgc = sga.add_parser("create", help="Create subgroup")
    sgc.add_argument("name", help="Subgroup name")
    sgc.add_argument("--creator", required=True, help="Creator agent ID")
    sgaa = sga.add_parser("add", help="Add agent to subgroup")
    sgaa.add_argument("id", help="Subgroup ID")
    sgaa.add_argument("agent", help="Agent ID to add")
    sga.add_parser("list", help="List subgroups")
    sgx = sga.add_parser("disband", help="Disband subgroup")
    sgx.add_argument("id", help="Subgroup ID")

    # norm
    nm = sub.add_parser("norm", help="Norm operations")
    nma = nm.add_subparsers(dest="action", required=True)
    nmr = nma.add_parser("record", help="Record norm")
    nmr.add_argument("key", help="Norm key")
    nmr.add_argument("value", help="Norm value")
    nmr.add_argument("--strength", type=float, default=1.0, help="Strength 0-1")
    nml = nma.add_parser("list", help="List norms")
    nml.add_argument("--key", help="Filter by key")

    # archetype
    ar = sub.add_parser("archetype", help="Archetype operations")
    ara = ar.add_subparsers(dest="action", required=True)
    araa = ara.add_parser("assign", help="Assign role to agent")
    araa.add_argument("agent", help="Agent ID")
    araa.add_argument("role", choices=ARCHETYPES, help="Archetype role")
    ara.add_parser("list", help="List assignments")

    # memory
    mem = sub.add_parser("memory", help="Collective memory")
    mema = mem.add_subparsers(dest="action", required=True)
    memr = mema.add_parser("recent", help="Get recent events")
    memr.add_argument("--limit", type=int, default=20, help="Max events")

    args = parser.parse_args()
    sociology = AgentSociology(args.data_dir)

    try:
        if args.cmd == "subgroup":
            if args.action == "create":
                g = sociology.create_subgroup(args.name, args.creator)
                print(f"[OK] Created subgroup: {g['name']} (id: {g['id']})")
            elif args.action == "add":
                g = sociology.add_to_subgroup(args.id, args.agent)
                if g:
                    print(f"[OK] Added {args.agent} to {g['name']}")
                else:
                    print("[X] Subgroup not found")
                    return 1
            elif args.action == "list":
                groups = sociology.list_subgroups()
                for g in groups:
                    print(f"  {g['id']}: {g['name']} ({len(g['agents'])} agents)")
                if not groups:
                    print("  No subgroups")
            elif args.action == "disband":
                if sociology.disband_subgroup(args.id):
                    print("[OK] Subgroup disbanded")
                else:
                    print("[X] Subgroup not found")
                    return 1

        elif args.cmd == "norm":
            if args.action == "record":
                n = sociology.record_norm(args.key, args.value, args.strength)
                print(f"[OK] Recorded norm: {n['key']} = {n['value']}")
            elif args.action == "list":
                norms = sociology.get_norms(getattr(args, "key", None))
                for n in norms:
                    print(f"  {n['key']}: {n['value']} (strength={n['strength']})")
                if not norms:
                    print("  No norms")

        elif args.cmd == "archetype":
            if args.action == "assign":
                sociology.assign_archetype(args.agent, args.role)
                print(f"[OK] {args.agent} -> {args.role}")
            elif args.action == "list":
                for agent, role in sociology.list_archetypes().items():
                    print(f"  {agent}: {role}")
                if not sociology.list_archetypes():
                    print("  No assignments")

        elif args.cmd == "memory":
            if args.action == "recent":
                events = sociology.get_memory(args.limit)
                for e in events:
                    print(f"  {e['timestamp']}: {e['event_type']} - {e['payload']}")

        return 0
    except ValueError as e:
        print(f"[X] {e}")
        return 1
    except Exception as e:
        print(f"[X] Error: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
