"""E09848 — Maison-atelier de fabrication des petites maquettes de tonnelle ; invention non canonique, recette métier v44."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v44 import construire_candidat,run
ROW={'origin': 'E09848', 'entrance_id': '109848', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+19_+12', 'plan_x': '2126.180000000', 'plan_z': '3330.240000000', 'game_x': '4960.180175781', 'game_y': '-0.039999999', 'game_z': '3112.239990234', 'angle_rad': '2.736152661', 'sx': '0.820000008', 'sy': '1.089087248', 'sz': '1.158620714', 'threshold_x': '4957.840403442', 'threshold_z': '3106.788776855', 'outward_x': '-0.394423120', 'outward_z': '-0.918928943', 'shell_width': '13.644800132', 'shell_depth': '11.864276109', 'ground_storey_height': '4.069919045', 'upper_storey_height': '3.387061341', 'storeys': '3', 'door_width': '1.853200018', 'door_height': '2.986277234', 'door_local_x': '0.000000000', 'door_local_z': '5.932138055', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=370
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
