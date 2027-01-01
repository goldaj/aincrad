"""E06307 — Maison-atelier de bourses à cordon noué et pièce ronde ; invention non canonique, recette métier v66."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v66 import construire_candidat,run
ROW={'origin': 'E06307', 'entrance_id': '106307', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+18_+09', 'plan_x': '1830.080000000', 'plan_z': '2745.380000000', 'game_x': '4664.080078125', 'game_y': '0.680480003', 'game_z': '2527.379882812', 'angle_rad': '0.248883951', 'sx': '0.926666660', 'sy': '1.039695263', 'sz': '0.915517217', 'threshold_x': '4662.925454407', 'threshold_z': '2531.922901001', 'outward_x': '-0.246322452', 'outward_z': '0.969187933', 'shell_width': '15.419733220', 'shell_depth': '9.374896307', 'ground_storey_height': '3.885341197', 'upper_storey_height': '3.233452268', 'storeys': '3', 'door_width': '2.094266651', 'door_height': '2.850844411', 'door_local_x': '0.000000000', 'door_local_z': '4.687448153', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=101
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
