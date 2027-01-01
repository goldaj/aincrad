"""E05780 — Maison-atelier de plaques à relief en trois arcs concentriques ; invention non canonique, recette métier v65."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v65 import construire_candidat,run
ROW={'origin': 'E05780', 'entrance_id': '105780', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+03_+09', 'plan_x': '-1907.040000000', 'plan_z': '2659.710000000', 'game_x': '926.960021973', 'game_y': '0.789999962', 'game_z': '2441.709960938', 'angle_rad': '2.870193944', 'sx': '1.104999952', 'sy': '0.983890533', 'sz': '1.232758594', 'threshold_x': '925.267980042', 'threshold_z': '2435.629265747', 'outward_x': '-0.268079211', 'outward_z': '-0.963396874', 'shell_width': '18.387199196', 'shell_depth': '12.623448007', 'ground_storey_height': '3.676798923', 'upper_storey_height': '3.059899559', 'storeys': '3', 'door_width': '2.497299891', 'door_height': '2.697827843', 'door_local_x': '0.000000000', 'door_local_z': '6.311724003', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=101
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
