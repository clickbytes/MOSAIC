# Graph Research Protocol (GRP), experimental v0.1

A graph-first research boilerplate for branching computational and engineering work. The original research-boilerplate keeps six permanent Markdown record types and generates views; GRP preserves its evidence discipline while changing the primary organization from sequential iteration to a dependency graph. This is a local pilot, not a change to the original repository.

## Canonical graph
research/graph.json has schema_version=1 and nodes. Each node has immutable id, kind, title, status, requires (dependency IDs), links (typed non-dependency relations), and optional artifact paths. Kinds: question Q, hypothesis H, model M, experiment E, result R, review V, decision D, task T, source S. Dependencies form a DAG; scientific relationships (supports, contradicts, tests, uses, supersedes, motivates) may form a separate directed graph. A dependency means completion prerequisite, not scientific proof. Use a new node to supersede a frozen item; retain old IDs and negative evidence. Status is scoped: planned, active, done, failed, blocked, open, refuted, withdrawn. Done means node-specific exit achieved, not hypothesis truth.

Experiments have a protocol path, prediction and falsifier in the protocol, explicit acceptance and independent oracle. Result nodes link their experiment and include SHA-256 of raw artifact and protocol, an execution commit, command, scope and outcome. Review nodes should record the actual reviewer and evidence limitations; automated validation does not make scientific judgments. A decision references evidence and alternatives; no evidence means planning only. Source nodes record reading level and provenance. Status transitions and append-only history are project policy; this initial validator verifies graph structure, references, files, DAG and hashes, not commit history, scientific validity, or temporal preregistration. Git history is the audit source; stronger ledger checks are a future task.

## Commands
- check: validate graph, typed identifiers, references, dependency cycles, artifact existence and result digests.
- next: print planned executable nodes whose prerequisites are done; print reasons for blocked nodes.
- graph: emit Mermaid dependency diagram (status labels, stable order).
- tests: include intentionally broken graph fixtures and independent experiment controls.

## Portability
Copy framework/, tools/research.py, tests/test_graph.py and adapt research/graph.json to a new project; keep relative paths and ID prefixes. No mandatory external dependencies. Templates and example node included. The graph JSON is not a full formal ontology; split graph into per-node files if concurrent edits become a bottleneck. A future boilerplate extraction should add schema migration, evidence ledger/history validation, graph diff, generated status page, artifact store, resource-aware scheduling and isolated runner. Do not create another repository without author request. After two real iterations decide whether this format is useful before standardizing it.
