"""E09027 — Maison-atelier de boîtes à laine et petit crochet de bois ; invention non canonique, recette métier v73."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v73 import construire_candidat,run
ROW={'origin': 'E09027', 'entrance_id': '109027', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+18_+11', 'plan_x': '1815.990000000', 'plan_z': '3212.300000000', 'game_x': '4649.990234375', 'game_y': '0.109999999', 'game_z': '2994.300048828', 'angle_rad': '0.470715302', 'sx': '1.010555564', 'sy': '1.135707974', 'sz': '0.916379323', 'threshold_x': '4647.862362823', 'threshold_z': '2998.481643372', 'outward_x': '-0.453523910', 'outward_z': '0.891244110', 'shell_width': '16.815644577', 'shell_depth': '9.383724264', 'ground_storey_height': '4.078327336', 'upper_storey_height': '3.532051800', 'storeys': '3', 'door_width': '2.283855574', 'door_height': '3.114111266', 'door_local_x': '0.000000000', 'door_local_z': '4.691862132', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=292
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
