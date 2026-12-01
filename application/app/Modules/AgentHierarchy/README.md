# Agent hierarchy

`HistoricalLineageReader::at` resolves the historical parent chain of an agent for an organization view on a single tenant-bound read snapshot. The chain includes the selected version ID, child, parent and effective interval for each link. A root has a null parent. Before the first child link the result is empty. Gaps, overlaps, missing ancestors and cycles fail the observation, as does exhaustion of the supplied total history-row budget.

Transaction reporting reads the independently stored assignment or transfer snapshot. Reparenting, hierarchy gates, policy and audit belong to the authorized hierarchy writer. Sources include `domains/03` §§3–5 and `database/06` §§4,18. [Reader](Infrastructure/Repositories/HistoricalLineageReader.php)

`CurrentHierarchyReader` loads the complete bounded current map for the bound tenant. `TenantHierarchy::withParent` projects a move on a copy and checks the entire resulting forest for cycles and depth, including descendants carried by the move. `descendantIds` returns organization membership for the supplied snapshot. Authorization and effective sensitive-report scope are separate.
