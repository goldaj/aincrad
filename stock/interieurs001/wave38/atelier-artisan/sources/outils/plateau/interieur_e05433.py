"""E05433 — Maison-atelier de montage des petites lanternes à cage à deux pans ; invention non canonique, recette métier v38."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v38 import construire_candidat,run
ROW={'origin': 'E05433', 'entrance_id': '105433', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+12_+09', 'plan_x': '471.400000000', 'plan_z': '2602.810000000', 'game_x': '3305.399902344', 'game_y': '0.870000005', 'game_z': '2384.810058594', 'angle_rad': '-2.426356716', 'sx': '0.977777747', 'sy': '1.061970949', 'sz': '0.915517222', 'threshold_x': '3308.473909912', 'threshold_z': '2381.271323242', 'outward_x': '0.655795553', 'outward_z': '-0.754938536', 'shell_width': '16.270221705', 'shell_depth': '9.374896355', 'ground_storey_height': '4.066286764', 'upper_storey_height': '3.302729652', 'storeys': '2', 'door_width': '2.209777708', 'door_height': '2.911924343', 'door_local_x': '0.000000000', 'door_local_z': '4.687448178', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=56
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
