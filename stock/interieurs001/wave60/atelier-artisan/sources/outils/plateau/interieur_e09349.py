"""E09349 — Maison-atelier de maquettes de kiosques à deux poutres biaisées ; invention non canonique, recette métier v60."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v60 import construire_candidat,run
ROW={'origin': 'E09349', 'entrance_id': '109349', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+04_+11', 'plan_x': '-1753.000000000', 'plan_z': '3258.700000000', 'game_x': '1081.000000000', 'game_y': '0.049999997', 'game_z': '3040.699951172', 'angle_rad': '0.671777221', 'sx': '0.922222230', 'sy': '0.983528733', 'sz': '1.183620670', 'threshold_x': '1077.228303223', 'threshold_z': '3045.443322754', 'outward_x': '-0.622378030', 'outward_z': '0.782716799', 'shell_width': '15.345777901', 'shell_depth': '12.120275664', 'ground_storey_height': '3.675446876', 'upper_storey_height': '3.058774360', 'storeys': '3', 'door_width': '2.084222239', 'door_height': '2.696835787', 'door_local_x': '0.000000000', 'door_local_z': '6.060137832', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=312
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
