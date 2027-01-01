"""E06108 — Maison-atelier de pots à col fermé et lèvre décalée ; invention non canonique, recette métier v54."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v54 import construire_candidat,run
ROW={'origin': 'E06108', 'entrance_id': '106108', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+13_+09', 'plan_x': '570.200000000', 'plan_z': '2711.940000000', 'game_x': '3404.199951172', 'game_y': '0.729999959', 'game_z': '2493.939941406', 'angle_rad': '0.713665155', 'sx': '1.198888879', 'sy': '1.087289095', 'sz': '1.136206920', 'threshold_x': '3400.391842957', 'threshold_z': '2498.337692566', 'outward_x': '-0.654608901', 'outward_z': '0.755967716', 'shell_width': '19.949510943', 'shell_depth': '11.634758862', 'ground_storey_height': '3.904455140', 'upper_storey_height': '3.381469085', 'storeys': '3', 'door_width': '2.709488866', 'door_height': '2.981346698', 'door_local_x': '0.000000000', 'door_local_z': '5.817379431', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=160
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
