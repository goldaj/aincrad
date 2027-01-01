"""E06803 — Maison-atelier de tressage des rubans à nœud triangulaire ; invention non canonique, recette métier v42."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v42 import construire_candidat,run
ROW={'origin': 'E06803', 'entrance_id': '106803', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+04_+10', 'plan_x': '-1655.020000000', 'plan_z': '2827.200000000', 'game_x': '1178.979980469', 'game_y': '0.583199978', 'game_z': '2609.199951172', 'angle_rad': '-2.746450122', 'sx': '0.835000023', 'sy': '0.975666225', 'sz': '0.872413772', 'threshold_x': '1180.699413452', 'threshold_z': '2605.077393494', 'outward_x': '0.384939741', 'outward_z': '-0.922941708', 'shell_width': '13.894400386', 'shell_depth': '8.933517022', 'ground_storey_height': '3.735825975', 'upper_storey_height': '3.034321960', 'storeys': '2', 'door_width': '1.887100052', 'door_height': '2.675276789', 'door_local_x': '0.000000000', 'door_local_z': '4.466758511', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=134
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
