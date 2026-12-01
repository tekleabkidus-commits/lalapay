# Iframe

The offline checkout status reader verifies one consumed, unexpired session and its transaction inside a bound read-only snapshot. It requires matching tenant, player, integration, direction and currency, then maps supported states to player-visible wording. The immutable requested amount is observed independently of financial finality.

From the frontend directory, run `npm run --silent render:backend-observation -- east player-deposit` or `npm run --silent render:backend-observation -- east player-withdrawal`. The existing harness's East and West examples use synthetic, isolated SQLite data. Its independent local viewer is bound to the selected checkout session and direction. West demonstrates an awaiting-payment deposit without verified instructions and a withdrawal awaiting a hold. East shows deposit confirmation and withdrawal processing while internal recovery and review labels stay private.

The reader has no public endpoint or login flow. Vault-backed payment instructions, terminal receipts and operational player authorization require their respective owner contracts.
