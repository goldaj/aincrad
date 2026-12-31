# Candidate batch (full materialized legacy artifacts)

This is **not the compact stock tracker**. An authored compact chunk and its archive receipts remain reserved until exact five artifacts have been materialized in a source commit. The input specifies one owner, one immutable source ref and an exact linear chain of 1-30 individually stageable candidates. No native QA, visual verdict or publication is produced.

Input schema: aincrad.candidate-batch-input/1:
- owner, base_main, source_ref (refs/heads/dot/interieurs001-batch-<owner>-<tag>), tip, toolkit_pin;
- shared_commits: exact SHA40 commits only for named shared paths, not mixed into house commits;
- shared_paths: exact common trunk and owner module paths, each hash attested; a pinned unchanged base module allowed;
- candidates: array of {cle, commits:[SHA40,...]}, exact isolated staging contract per address.

Procedure: from a normal complete SHA1 repo with refs locally available (no partial clone, replace refs, inherited git directory), run manifest with --repo, --input, --expected-input-sha256, --out. Inspect manifest, confirm package source/toolkit versions and hashes. The tool checks exact branch chain, source artifacts, ordinary blobs, GLB header, plan route/view presence; it does not rebuild or render. Existing staging helper verifies the per-address source contract. New executable files or foreign paths are refused. Per-address commit order is preserved.

Run dry with those arguments plus --manifest and --expected-manifest-sha256, --main, --registry, --expected-refs-sha256, --inventory-csv and --inventory-summary. Use the exact fresh live heads and verified baseline inventory; no remote object fetch implicit. It checks active reserved owner, no competing branch/artifact, no main publication and exact current source ref. Proposed registry changes only the target entries reserved->candidate with exact frozen source tip, preserving previous history. Each per-address commit chain remains in the manifest, and must be used for later isolated staging. Preserve manifest and explicit reviewed proposal outside repository checkout and Git directories.

Apply additionally needs --proposal/--expected-proposal-sha256 and explicit --confirm-coordinator-apply. Require a coordinator-controlled pause for all refs and registry protection against force, delete or rewind; no claim that normal FF is atomic CAS across arbitrary external writers. No auto retry; uncertain transport is verified once, never blindly retried. Reconstruct the entire proposal canonically with exact event identities, re-read all heads before git commit and normal FF publish, verify all target entries and remote registry ancestry after. Exit 3 on confirmed candidate transition with descendant/other ref drift, requiring human review. Keep all source refs immutable until individual staging/publication. No actual apply without separate coordinator review and permission. This tool is independent of root's compact source-only stock policy.

Synthetic tests use only temporary local bare repos. No real assets, engine or remote production.
