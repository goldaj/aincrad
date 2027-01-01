"""E06371 — Maison-atelier de glaçage de vases à lèvres de deux couleurs ; invention non canonique, recette métier v39."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v39 import construire_candidat,run
ROW={'origin': 'E06371', 'entrance_id': '106371', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+04_+09', 'plan_x': '-1585.130000000', 'plan_z': '2756.820000000', 'game_x': '1248.869995117', 'game_y': '0.669999957', 'game_z': '2538.820068359', 'angle_rad': '-2.815739688', 'sx': '1.103888907', 'sy': '1.060549259', 'sz': '0.891379330', 'threshold_x': '1250.330964966', 'threshold_z': '2534.496365662', 'outward_x': '0.320116983', 'outward_z': '-0.947378022', 'shell_width': '18.368711420', 'shell_depth': '9.127724342', 'ground_storey_height': '3.963272582', 'upper_storey_height': '3.298308196', 'storeys': '3', 'door_width': '2.494788931', 'door_height': '2.908026069', 'door_local_x': '0.000000000', 'door_local_z': '4.563862171', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=132
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
