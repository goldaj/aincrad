"""E08632 — Atelier des petits bourses à cordon et nœud ; invention non canonique, recette métier v19."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v19 import construire_candidat,run
ROW={'origin': 'E08632', 'entrance_id': '108632', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+18_+11', 'plan_x': '1786.920000000', 'plan_z': '3151.030000000', 'game_x': '4620.919921875', 'game_y': '0.187879995', 'game_z': '2933.030029297', 'angle_rad': '-2.700897010', 'sx': '1.069999998', 'sy': '1.105553508', 'sz': '1.218965481', 'threshold_x': '4623.582181396', 'threshold_z': '2927.385231323', 'outward_x': '0.426568746', 'outward_z': '-0.904455142', 'shell_width': '17.804799960', 'shell_depth': '12.482206523', 'ground_storey_height': '3.970042647', 'upper_storey_height': '3.438271409', 'storeys': '3', 'door_width': '2.418199995', 'door_height': '3.031427718', 'door_local_x': '0.000000000', 'door_local_z': '6.241103262', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=327
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
