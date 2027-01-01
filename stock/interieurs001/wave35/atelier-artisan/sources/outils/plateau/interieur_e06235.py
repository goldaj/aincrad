"""E06235 — Maison-atelier de montage des petits porte-bougies à capot rond ; invention non canonique, recette métier v35."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v35 import construire_candidat,run
ROW={'origin': 'E06235', 'entrance_id': '106235', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+12_+09', 'plan_x': '341.580000000', 'plan_z': '2733.330000000', 'game_x': '3175.580078125', 'game_y': '0.699999988', 'game_z': '2515.330078125', 'angle_rad': '-2.470164489', 'sx': '1.036111144', 'sy': '0.976183474', 'sz': '0.953448276', 'threshold_x': '3178.616979065', 'threshold_z': '2511.508064270', 'outward_x': '0.622104780', 'outward_z': '-0.782933997', 'shell_width': '17.240889435', 'shell_depth': '9.763310346', 'ground_storey_height': '3.647997643', 'upper_storey_height': '3.035930604', 'storeys': '3', 'door_width': '2.341611185', 'door_height': '2.676695086', 'door_local_x': '0.000000000', 'door_local_z': '4.881655173', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=82
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
