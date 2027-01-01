"""E06156 — Atelier des porte-anneaux décoratifs à galbe ; invention non canonique, recette métier v17."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v17 import construire_candidat,run
ROW={'origin': 'E06156', 'entrance_id': '106156', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+14_+09', 'plan_x': '896.200000000', 'plan_z': '2720.450000000', 'game_x': '3730.199951172', 'game_y': '0.719999969', 'game_z': '2502.449951172', 'angle_rad': '2.611885227', 'sx': '0.985555554', 'sy': '1.077161193', 'sz': '1.197413759', 'threshold_x': '3727.102196045', 'threshold_z': '2497.159382935', 'outward_x': '-0.505280885', 'outward_z': '-0.862954939', 'shell_width': '16.399644426', 'shell_depth': '12.261516888', 'ground_storey_height': '4.124450208', 'upper_storey_height': '3.349971310', 'storeys': '2', 'door_width': '2.227355553', 'door_height': '2.953575991', 'door_local_x': '0.000000000', 'door_local_z': '6.130758444', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=100
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
