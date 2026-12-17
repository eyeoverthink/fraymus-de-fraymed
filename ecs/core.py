"""
DE-FRAYMED ECS Core
Entity, Component, System registry, and Synapse communication bus.
"""

from dataclasses import dataclass, field
import time
import uuid
from typing import Dict, List, Type, Set, Optional, Any


class Entity:
    """An Entity is an immutable identifier in the ECS."""
    def __init__(self, entity_id: Optional[str] = None):
        self.id: str = entity_id or str(uuid.uuid4())

    def __repr__(self) -> str:
        return f"Entity({self.id})"

    def __hash__(self) -> int:
        return hash(self.id)

    def __eq__(self, other: Any) -> bool:
        return isinstance(other, Entity) and self.id == other.id


class Component:
    """Base class for all pure-data components."""
    BITMASK: int = 0


class System:
    """Stateless processor executing logic across matching entities."""
    required_mask: int = 0

    def update(self, em: "EntityManager", dt: float = 0.0, **kwargs) -> Any:
        raise NotImplementedError


class EntityManager:
    """Manages entity lifecycles, component attachments, and bitmask queries."""
    def __init__(self):
        self._entities: Set[Entity] = set()
        self._components: Dict[Type[Component], Dict[Entity, Component]] = {}
        self._entity_masks: Dict[Entity, int] = {}

    def create_entity(self, entity_id: Optional[str] = None) -> Entity:
        entity = Entity(entity_id)
        self._entities.add(entity)
        self._entity_masks[entity] = 0
        return entity

    def destroy_entity(self, entity: Entity) -> None:
        if entity in self._entities:
            for comp_type in self._components:
                self._components[comp_type].pop(entity, None)
            self._entity_masks.pop(entity, None)
            self._entities.remove(entity)

    def add_component(self, entity: Entity, component: Component) -> None:
        comp_type = type(component)
        if comp_type not in self._components:
            self._components[comp_type] = {}
        self._components[comp_type][entity] = component
        self._entity_masks[entity] = self._entity_masks.get(entity, 0) | component.BITMASK

    def get_component(self, entity: Entity, comp_type: Type[Component]) -> Optional[Any]:
        return self._components.get(comp_type, {}).get(entity)

    def has_component(self, entity: Entity, comp_type: Type[Component]) -> bool:
        return entity in self._components.get(comp_type, {})

    def query(self, mask: int) -> List[Entity]:
        """Returns all entities whose component bitmask satisfies the required mask."""
        return [
            entity for entity, ent_mask in self._entity_masks.items()
            if (ent_mask & mask) == mask
        ]


@dataclass
class SynapsePacket:
    """Inter-system message packet following the Unified Synapse protocol."""
    source: str
    destination: str
    packet_type: str  # DATA, CONTROL, EVENT, QUERY
    payload: Any
    priority: str = "MEDIUM"  # LOW, MEDIUM, HIGH, CRITICAL
    timestamp: float = field(default_factory=time.time)
    correlation_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    phi_resonance: float = 1.6180339887


class SynapseBus:
    """Message broker routing packets and event broadcasts across agencies and systems."""
    def __init__(self):
        self._queue: List[SynapsePacket] = []
        self._subscribers: Dict[str, List[Any]] = {}

    def send(self, packet: SynapsePacket) -> None:
        self._queue.append(packet)

    def subscribe(self, event_type: str, callback: Any) -> None:
        if event_type not in self._subscribers:
            self._subscribers[event_type] = []
        self._subscribers[event_type].append(callback)

    def broadcast(self, packet: SynapsePacket) -> None:
        for cb in self._subscribers.get(packet.packet_type, []):
            cb(packet)

    def flush(self) -> List[SynapsePacket]:
        packets = list(self._queue)
        self._queue.clear()
        return packets
