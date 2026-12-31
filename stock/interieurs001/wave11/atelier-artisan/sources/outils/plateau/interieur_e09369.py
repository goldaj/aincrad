"""E09369 — Atelier des figurines d’oiseaux en bois ; invention non canonique, recette métier v11."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v11 import construire_candidat,run
ROW={'origin': 'E09369', 'entrance_id': '109369', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+18_+11', 'plan_x': '1872.140000000', 'plan_z': '3261.130000000', 'game_x': '4706.140136719', 'game_y': '0.049999997', 'game_z': '3043.129882812', 'angle_rad': '-2.710321788', 'sx': '1.175555506', 'sy': '1.024894834', 'sz': '0.825000014', 'threshold_x': '4707.905876923', 'threshold_z': '3039.292652283', 'outward_x': '0.418025639', 'outward_z': '-0.908435229', 'shell_width': '19.561243627', 'shell_depth': '8.448000144', 'ground_storey_height': '3.830031993', 'upper_storey_height': '3.187422932', 'storeys': '3', 'door_width': '2.656755445', 'door_height': '2.810261634', 'door_local_x': '0.000000000', 'door_local_z': '4.224000072', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=321
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
