"""E05581 — Maison-atelier de montage des petits repose-cruches à pieds croisés ; invention non canonique, recette métier v45."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v45 import construire_candidat,run
ROW={'origin': 'E05581', 'entrance_id': '105581', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+04_+09', 'plan_x': '-1648.790000000', 'plan_z': '2626.260000000', 'game_x': '1185.209960938', 'game_y': '0.829999983', 'game_z': '2408.260009766', 'angle_rad': '-2.557430988', 'sx': '0.732222237', 'sy': '1.117732525', 'sz': '0.937068947', 'threshold_x': '1187.855945129', 'threshold_z': '2404.257812195', 'outward_x': '0.551500259', 'outward_z': '-0.834174721', 'shell_width': '12.184178017', 'shell_depth': '9.595586014', 'ground_storey_height': '4.176966445', 'upper_storey_height': '3.476148152', 'storeys': '3', 'door_width': '1.654822255', 'door_height': '3.064822583', 'door_local_x': '0.000000000', 'door_local_z': '4.797793007', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=74
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
