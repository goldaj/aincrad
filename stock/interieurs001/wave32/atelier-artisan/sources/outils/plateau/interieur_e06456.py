"""E06456 — Maison-atelier de tressage des rubans de deux couleurs à lisières ; invention non canonique, recette métier v32."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v32 import construire_candidat,run
ROW={'origin': 'E06456', 'entrance_id': '106456', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+18_+09', 'plan_x': '2018.220000000', 'plan_z': '2770.080000000', 'game_x': '4852.220214844', 'game_y': '0.659999967', 'game_z': '2552.080078125', 'angle_rad': '-2.830924048', 'sx': '1.398333383', 'sy': '1.099052787', 'sz': '1.021551701', 'threshold_x': '4853.819106750', 'threshold_z': '2547.100113220', 'outward_x': '0.305695304', 'outward_z': '-0.952129393', 'shell_width': '23.268267486', 'shell_depth': '10.460689419', 'ground_storey_height': '4.107160264', 'upper_storey_height': '3.418054167', 'storeys': '3', 'door_width': '3.160233445', 'door_height': '3.013602741', 'door_local_x': '0.000000000', 'door_local_z': '5.230344710', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=164
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
