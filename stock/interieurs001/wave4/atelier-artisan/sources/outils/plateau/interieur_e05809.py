"""E05809 — Écuelles sur pied du foyer ; invention non canonique, recette métier v4."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v4 import construire_candidat,run
ROW={'origin': 'E05809', 'entrance_id': '105809', 'model': 'Rue3', 'bank': 'ville', 'role_hint': 'Poterie', 'roof': 'pale', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+14_+09', 'plan_x': '809.700000000', 'plan_z': '2663.330000000', 'game_x': '3643.699951172', 'game_y': '0.788679957', 'game_z': '2445.330078125', 'angle_rad': '-0.562694155', 'sx': '1.241111055', 'sy': '1.072264314', 'sz': '1.197413851', 'threshold_x': '3646.970508118', 'threshold_z': '2450.515602417', 'outward_x': '0.533466904', 'outward_z': '0.845820940', 'shell_width': '20.652087959', 'shell_depth': '12.261517837', 'ground_storey_height': '4.133578929', 'upper_storey_height': '3.334742016', 'storeys': '3', 'door_width': '2.305984341', 'door_height': '2.861873453', 'door_local_x': '0.000000000', 'door_local_z': '6.130758919', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=130
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
