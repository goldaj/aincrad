"""E06880 — Maison-atelier de montage des carnets à deux bandes ; invention non canonique, recette métier v27."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v27 import construire_candidat,run
ROW={'origin': 'E06880', 'entrance_id': '106880', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+06_+10', 'plan_x': '-1193.330000000', 'plan_z': '2841.960000000', 'game_x': '1640.670043945', 'game_y': '0.569999993', 'game_z': '2623.959960938', 'angle_rad': '-0.333183368', 'sx': '1.381666625', 'sy': '1.019002676', 'sz': '1.221551766', 'threshold_x': '1642.715545959', 'threshold_z': '2629.870354614', 'outward_x': '0.327052982', 'outward_z': '0.945006004', 'shell_width': '22.990932633', 'shell_depth': '12.508690084', 'ground_storey_height': '4.107599787', 'upper_storey_height': '3.169098322', 'storeys': '2', 'door_width': '3.122566572', 'door_height': '2.794105338', 'door_local_x': '0.000000000', 'door_local_z': '6.254345042', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=222
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
