"""E06643 — Maison-atelier de compotiers à pied large et quatre grains ; invention non canonique, recette métier v72."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v72 import construire_candidat,run
ROW={'origin': 'E06643', 'entrance_id': '106643', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+05_+10', 'plan_x': '-1468.350000000', 'plan_z': '2801.360000000', 'game_x': '1365.650024414', 'game_y': '0.620000005', 'game_z': '2583.360107422', 'angle_rad': '-2.848202814', 'sx': '1.211666691', 'sy': '1.006473184', 'sz': '0.903448281', 'threshold_x': '1366.987758636', 'threshold_z': '2578.932110901', 'outward_x': '0.289198869', 'outward_z': '-0.957269039', 'shell_width': '20.162133736', 'shell_depth': '9.251310402', 'ground_storey_height': '3.614245202', 'upper_storey_height': '3.130131601', 'storeys': '3', 'door_width': '2.738366721', 'door_height': '2.759749470', 'door_local_x': '0.000000000', 'door_local_z': '4.625655201', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=135
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
