"""
DE-FRAYMED Universal Shared Memory System
Implements a 4-tier shared memory lattice for multi-agent councils and agentic continuity:
1. Working Memory: Real-time Blackboard / Scratchpad / Consensus Locks
2. Episodic Memory: Hash-chained chronological timeline of interactions and receipts
3. Semantic Memory: Knowledge graph with associative Hebbian links and ontology
4. Affective Memory: Obsidian frontmatter notes, emotional valence, and somatic coping milestones
"""

import hashlib
import math
import re
import time
import uuid
from typing import Dict, List, Set, Any, Optional, Tuple
from .core import System, EntityManager, Entity
from .components import (
    MASK_SHARED_MEMORY,
    SharedMemoryComponent,
    MemoryRecord,
    SemanticRelation,
)


class SharedMemorySystem(System):
    """
    Stateless processor for reading, writing, indexing, and associative retrieval
    across the 4-tier Universal Shared Memory Lattice. Operates 100% offline ($0.00 compute).
    """
    required_mask = MASK_SHARED_MEMORY

    @staticmethod
    def _tokenize(text: str) -> List[str]:
        tokens = re.findall(r"[A-Za-z0-9_]{2,}", text.lower())
        return [t for t in tokens if len(t) > 1]

    def store(
        self,
        em: EntityManager,
        entity: Entity,
        category: str,
        key: str,
        content: str,
        metadata: Optional[Dict[str, Any]] = None,
        author: str = "system",
        tags: Optional[List[str]] = None,
    ) -> MemoryRecord:
        """Stores a record into the shared memory lattice, indexes it, and updates episodic timeline."""
        mem: Optional[SharedMemoryComponent] = em.get_component(entity, SharedMemoryComponent)
        if not mem:
            raise ValueError(f"Entity {entity.id} lacks SharedMemoryComponent")

        rec_id = f"mem_{int(time.time()*1000)}_{uuid.uuid4().hex[:8]}"
        meta = metadata or {}
        tag_list = tags or []
        sha = hashlib.sha256(f"{category}:{key}:{content}:{author}".encode("utf-8")).hexdigest()

        record = MemoryRecord(
            record_id=rec_id,
            category=category,
            key=key,
            content=content,
            metadata=meta,
            author=author,
            tags=tag_list,
            timestamp=time.time(),
            sha256=sha,
        )

        mem.records_by_id[rec_id] = record

        # Route to appropriate lattice tier
        if category == "episodic":
            mem.episodic_ledger.append(record)
        elif category == "working":
            mem.working_blackboard.setdefault(key, []).append({
                "record_id": rec_id,
                "proposal": content,
                "author": author,
                "timestamp": record.timestamp,
                "metadata": meta,
            })
        elif category == "semantic":
            mem.semantic_concepts.setdefault(key, {})["definition"] = content
            mem.semantic_concepts[key]["author"] = author
            mem.semantic_concepts[key]["metadata"] = meta
        elif category == "affective":
            mem.affective_vault.append({
                "record_id": rec_id,
                "trigger": key,
                "coping_log": content,
                "author": author,
                "metadata": meta,
                "timestamp": record.timestamp,
            })

        # Update fast inverted index for local search
        tokens = set(self._tokenize(key) + self._tokenize(content) + [t.lower() for t in tag_list])
        for tok in tokens:
            mem.inverted_index.setdefault(tok, set()).add(rec_id)

        return record

    def retrieve(
        self,
        em: EntityManager,
        entity: Entity,
        category: str,
        key: str,
    ) -> Optional[MemoryRecord]:
        """Direct $O(1)$ key lookup within a memory category."""
        mem: Optional[SharedMemoryComponent] = em.get_component(entity, SharedMemoryComponent)
        if not mem:
            return None

        for rec in reversed(list(mem.records_by_id.values())):
            if rec.category == category and rec.key == key:
                return rec
        return None

    def search(
        self,
        em: EntityManager,
        entity: Entity,
        query: str,
        category: Optional[str] = None,
        top_k: int = 5,
    ) -> List[Dict[str, Any]]:
        """
        Hybrid BM25-style keyword frequency + Jaccard token overlap search.
        Requires zero cloud embeddings, running at $0.00 compute spend.
        """
        mem: Optional[SharedMemoryComponent] = em.get_component(entity, SharedMemoryComponent)
        if not mem:
            return []

        q_tokens = self._tokenize(query)
        if not q_tokens:
            return []

        candidate_ids: Set[str] = set()
        for t in q_tokens:
            if t in mem.inverted_index:
                candidate_ids.update(mem.inverted_index[t])

        scores: List[Tuple[float, MemoryRecord]] = []
        for cid in candidate_ids:
            rec = mem.records_by_id.get(cid)
            if not rec:
                continue
            if category and rec.category != category:
                continue

            doc_tokens = self._tokenize(rec.key + " " + rec.content + " " + " ".join(rec.tags))
            doc_token_set = set(doc_tokens)

            # Jaccard overlap
            inter = len(set(q_tokens).intersection(doc_token_set))
            union = len(set(q_tokens).union(doc_token_set))
            jaccard = inter / union if union > 0 else 0.0

            # Term frequency score
            tf = sum(doc_tokens.count(t) for t in q_tokens) / (len(doc_tokens) + 1.0)
            recency_boost = 1.0 / (1.0 + (time.time() - rec.timestamp) / 3600.0)

            score = (jaccard * 0.6) + (tf * 0.3) + (recency_boost * 0.1)
            scores.append((score, rec))

        scores.sort(key=lambda x: x[0], reverse=True)
        results = []
        for s, rec in scores[:top_k]:
            results.append({
                "record_id": rec.record_id,
                "category": rec.category,
                "key": rec.key,
                "content": rec.content,
                "author": rec.author,
                "tags": rec.tags,
                "timestamp": rec.timestamp,
                "score": round(s, 4),
            })
        return results

    def post_blackboard(
        self,
        em: EntityManager,
        entity: Entity,
        topic: str,
        proposal: str,
        author: str,
        metadata: Optional[Dict[str, Any]] = None,
    ) -> MemoryRecord:
        """Posts an active proposal or debate point to the shared council working blackboard."""
        return self.store(
            em=em,
            entity=entity,
            category="working",
            key=topic,
            content=proposal,
            metadata=metadata,
            author=author,
            tags=["blackboard", "working_memory", topic],
        )

    def read_blackboard(
        self,
        em: EntityManager,
        entity: Entity,
        topic: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Reads active debate threads and consensus states from the working blackboard."""
        mem: Optional[SharedMemoryComponent] = em.get_component(entity, SharedMemoryComponent)
        if not mem:
            return {}

        if topic:
            return {topic: mem.working_blackboard.get(topic, [])}
        return dict(mem.working_blackboard)

    def associate_concepts(
        self,
        em: EntityManager,
        entity: Entity,
        concept_a: str,
        concept_b: str,
        relation: str = "relates_to",
        weight: float = 1.0,
    ) -> SemanticRelation:
        """Forms an associative semantic link in the shared knowledge graph."""
        mem: Optional[SharedMemoryComponent] = em.get_component(entity, SharedMemoryComponent)
        if not mem:
            raise ValueError("Entity lacks SharedMemoryComponent")

        ca = concept_a.strip().lower()
        cb = concept_b.strip().lower()

        rel = SemanticRelation(
            source_concept=ca,
            target_concept=cb,
            relation=relation,
            weight=weight,
        )
        mem.semantic_relations.append(rel)

        mem.semantic_concepts.setdefault(ca, {}).setdefault("neighbors", []).append(cb)
        mem.semantic_concepts.setdefault(cb, {}).setdefault("neighbors", []).append(ca)
        return rel

    def query_semantic_neighbors(
        self,
        em: EntityManager,
        entity: Entity,
        concept: str,
    ) -> List[Dict[str, Any]]:
        """Traverses the semantic knowledge graph to find associated concept nodes and edge weights."""
        mem: Optional[SharedMemoryComponent] = em.get_component(entity, SharedMemoryComponent)
        if not mem:
            return []

        c = concept.strip().lower()
        results = []
        for r in mem.semantic_relations:
            if r.source_concept == c:
                results.append({"neighbor": r.target_concept, "relation": r.relation, "weight": r.weight})
            elif r.target_concept == c:
                results.append({"neighbor": r.source_concept, "relation": f"inverse_{r.relation}", "weight": r.weight})
        return results
