"""E06790 — Atelier des feuillets à marques de ruban ; invention non canonique, recette métier v14."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v14 import construire_candidat,run
ROW={'origin': 'E06790', 'entrance_id': '106790', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+05_+10', 'plan_x': '-1406.520000000', 'plan_z': '2825.460000000', 'game_x': '1427.479980469', 'game_y': '0.589999974', 'game_z': '2607.459960938', 'angle_rad': '0.376467538', 'sx': '0.825555540', 'sy': '1.083501339', 'sz': '1.115517216', 'threshold_x': '1425.380236969', 'threshold_z': '2612.771431274', 'outward_x': '-0.367637689', 'outward_z': '0.929969101', 'shell_width': '13.737244188', 'shell_depth': '11.422896289', 'ground_storey_height': '3.890853308', 'upper_storey_height': '3.369689164', 'storeys': '3', 'door_width': '1.865755521', 'door_height': '2.970960671', 'door_local_x': '0.000000000', 'door_local_z': '5.711448144', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=143
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
