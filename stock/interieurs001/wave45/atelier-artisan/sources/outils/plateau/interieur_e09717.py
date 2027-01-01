"""E09717 — Maison-atelier de montage des petits porte-linges à traverse oblique ; invention non canonique, recette métier v45."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v45 import construire_candidat,run
ROW={'origin': 'E09717', 'entrance_id': '109717', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+00_+12', 'plan_x': '-2642.950000000', 'plan_z': '3308.860000000', 'game_x': '191.050003052', 'game_y': '-0.010000000', 'game_z': '3090.860107422', 'angle_rad': '-2.537534204', 'sx': '0.838333322', 'sy': '1.031798840', 'sz': '0.924137911', 'threshold_x': '193.737484436', 'threshold_z': '3086.965835876', 'outward_x': '0.567987397', 'outward_z': '-0.823037251', 'shell_width': '13.949866483', 'shell_depth': '9.463172208', 'ground_storey_height': '3.855832263', 'upper_storey_height': '3.208894391', 'storeys': '3', 'door_width': '1.894633308', 'door_height': '2.829192418', 'door_local_x': '0.000000000', 'door_local_z': '4.731586104', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=314
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
