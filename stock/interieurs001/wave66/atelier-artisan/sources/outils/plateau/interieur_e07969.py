"""E07969 — Maison-atelier de pots à feuilles rondes et tige en arc ; invention non canonique, recette métier v66."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v66 import construire_candidat,run
ROW={'origin': 'E07969', 'entrance_id': '107969', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+07_+11', 'plan_x': '-1026.570000000', 'plan_z': '3036.550000000', 'game_x': '1807.430053711', 'game_y': '0.319999993', 'game_z': '2818.550048828', 'angle_rad': '3.082775060', 'sx': '0.886111137', 'sy': '1.109810114', 'sz': '0.997413818', 'threshold_x': '1807.129859600', 'threshold_z': '2813.452120972', 'outward_x': '-0.058783686', 'outward_z': '-0.998270744', 'shell_width': '14.744889321', 'shell_depth': '10.213517501', 'ground_storey_height': '4.147360396', 'upper_storey_height': '3.451509454', 'storeys': '3', 'door_width': '2.002611170', 'door_height': '3.043099332', 'door_local_x': '0.000000000', 'door_local_z': '5.106758750', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=191
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
