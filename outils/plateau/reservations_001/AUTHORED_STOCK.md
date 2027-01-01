# Authored stock archive evidence (read-only)

A compact stock manifest is not a candidate or a QA validation. The owner is still reserved in the ordinary-address registry until the coordinator materializes exact artifacts in a source commit and follows the candidate flow. This tool verifies bytes of all required ZIP archives; it does not extract, regenerate, inspect rendered geometry or update any ref.

Input aincrad.authored-stock/2, exact fields:
- owner; reservation_pin (Git commit SHA40); reservation_sha256 (raw exported reservation Git blob SHA256); toolkit_pin (generation dependency SHA40);
- shared_sources (1–128 explicitly pinned Python source paths): map of repository source path to canonical LF SHA256, including common trunk; declare all actual versions;
- archives: map of archive SHA256 to {bytes, members:{zip member path:{sha256,bytes}}}. Include all regular files, also transfer manifest and receipt. Explicit directory entries carry no payload. Archive SHA binds compressed bytes; member SHA independently binds decompressed bytes. No external URL, internal Library ID, username or local path in public contract. Retain the private locator map only in authorized operational storage.
- records: map of 1-30 actual ordinary E keys (positive, non-iconic) or R0000 through R1809 ordinary Rue keys or L0000 through L1687 Logette keys to exactly five files (GLB, plan, source recipe, fiche, editable Blend), each mapping repo-relative path to {archive_sha256,member,sha256,bytes}. Archive member must match exact repo-relative suffix. No implied QA count.

Coordinator must obtain historical snapshot directly with git show <pin>:reservations.json in an authorized complete repo, independently verify Git commit provenance and raw bytes SHA, and pass that exact JSON to CLI. Verifier only checks submitted bytes vs declared SHA and pin; it cannot authenticate that the supplied JSON is the Git blob of that commit, nor prove reservation status remained current. Before materialization or a candidate CAS, use a fresh live reservation and all-heads exclusion snapshot, not historical receipt.

Example CLI (scratch, no Git writes):
python -B verify_stock_archives.py --manifest stock.json --expected-manifest-sha256 <64hex> --registry-json registry.json --expected-reservation-pin <40hex> --archive <64hex> chunk1.zip --archive <64hex> chunk2.zip --out fresh-report.json

Repeat --archive for each required ZIP. Optional repeat --key to select addresses; all archive files in required ZIPs are still fully hashed, but only selected address five paths are identified as selected artifacts. Missing or extra archive args, missing or extra ZIP files, duplicate casefolded names, path traversal, encrypted/special members, modified archive, size budget, wrong owner / state, invalid five paths, incomplete manifests all refuse. CLI writes a fresh exclusive report: keep outputs outside repo in trusted coordinator scratch. No extraction helper is provided; any future materializer must independently harden extraction, special Windows paths, file permissions, destination roots, no overwrite and verify exact extracted bytes. Outputs never authorize publication. ZIP SHA is reread after verification with same handle.

Selected plan JSON format and integer id must exactly match E (100000+number), R (200000+number) or L (300000+number). GLB framing only for selected exact GLBs (magic/version/declared count and first JSON chunk type). No full GLB/Blend parse, complete plan schema, semantic route, geometry-distinctness, source executable validation or artist verdict. Those remain separate diagnostics and native QA. Shared source SHA is declared here and must be independently compared to exact source/tool pin; this archive verifier does not read a source checkout. A report is an archive integrity witness, not successful construction or playable proof.

Tests use synthetic ZIPs and fake historical registry JSON only.

L extension preserves all earlier E-only receipts at their original code pin. R keys remain outside this stock verifier until separately scoped.


## Reprendre apres un reset de calcul cloud

Avant tout rendu ou export d'une vague, sauvegarder hors du compute volatil les recettes, profils et lignes d'inventaire exactes, tous les modules partages epingles, les versions Blender/toolkit et le pin du registre. Les identifiants et locators d'archives restent dans la carte privee autorisee, jamais dans le depot public. Une construction locale ou en memoire ne compte pas comme stock durable.

A chaque sous-lot d'au plus dix adresses exportees, former immediatement l'archive avec les cinq artefacts exacts par adresse, calculer SHA256 et octets de l'archive et de chaque membre, conserver le manifeste de transfert et la preuve de stockage durable. Ne pas attendre la fin d'une vague de trente. Conserver les sources compactes et les modules uniques par leur empreinte dans le flux normal de stock. Ne retirer les duplicatas locaux qu'apres verification de disponibilite des archives et sources, sans supprimer la seule copie.

Apres un reset, repartir des archives durables deja identifiees, reverifier les SHA et membres, reconstruire le contrat authored-stock/2 a partir des octets originaux et de l'ancien registre epingle, puis recalculer la preuve. Ne pas reconstruire silencieusement une archive perdue ni conserver son ancien compteur/SHA. Une adresse dont les payloads n'ont jamais ete sauvegardes reste reservee/non comptee ; si elle doit etre regeneree, creer une version prospective explicite, nouveau manifeste/SHA/provenance, et garder les anciennes versions connues distinctes. Cette reprise ne vaut ni recette native, ni avis artistique, ni publication.

L'index de stock continu (STOCK_INDEX.md) reunit ces preuves sans transformer une absence de validation en verdict et propose uniquement une file de travail consultative. Toute materialisation et tout passage en candidat restent soumis au controle frais du registre et aux validations individuelles.
