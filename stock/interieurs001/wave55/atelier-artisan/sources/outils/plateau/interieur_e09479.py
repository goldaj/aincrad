"""E09479 — Maison-atelier de boîtes à accessoires avec cuillère en bois ; invention non canonique, recette métier v55."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v55 import construire_candidat,run
ROW={'origin': 'E09479', 'entrance_id': '109479', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+09_+11', 'plan_x': '-315.950000000', 'plan_z': '3275.250000000', 'game_x': '2518.050048828', 'game_y': '0.029999999', 'game_z': '3057.250000000', 'angle_rad': '0.358316111', 'sx': '1.343888841', 'sy': '1.103855014', 'sz': '1.173275817', 'threshold_x': '2515.943346863', 'threshold_z': '3062.875648804', 'outward_x': '-0.350697788', 'outward_z': '0.936488687', 'shell_width': '22.362310310', 'shell_depth': '12.014344366', 'ground_storey_height': '3.963943355', 'upper_storey_height': '3.432989093', 'storeys': '3', 'door_width': '3.037188780', 'door_height': '3.026770448', 'door_local_x': '0.000000000', 'door_local_z': '6.007172183', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=356
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
