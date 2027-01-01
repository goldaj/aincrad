"""E06724 — Maison-atelier de montage des carnets à trois marques de coin ; invention non canonique, recette métier v31."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v31 import construire_candidat,run
ROW={'origin': 'E06724', 'entrance_id': '106724', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+08_+10', 'plan_x': '-705.270000000', 'plan_z': '2813.540000000', 'game_x': '2128.729980469', 'game_y': '0.607840002', 'game_z': '2595.540039062', 'angle_rad': '-2.708925542', 'sx': '0.709444436', 'sy': '1.117203474', 'sz': '0.844827597', 'threshold_x': '2130.543642273', 'threshold_z': '2591.613115234', 'outward_x': '0.419293630', 'outward_z': '-0.907850677', 'shell_width': '11.805155423', 'shell_depth': '8.651034595', 'ground_storey_height': '4.011877675', 'upper_storey_height': '3.474502804', 'storeys': '3', 'door_width': '1.603344426', 'door_height': '3.063371926', 'door_local_x': '0.000000000', 'door_local_z': '4.325517298', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=163
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
