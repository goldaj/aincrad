"""E09290 — Maison-atelier de montage des petits mobiles à trois pendants ; invention non canonique, recette métier v27."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v27 import construire_candidat,run
ROW={'origin': 'E09290', 'entrance_id': '109290', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+14_+11', 'plan_x': '885.750000000', 'plan_z': '3249.410000000', 'game_x': '3719.750000000', 'game_y': '0.059999999', 'game_z': '3031.409912109', 'angle_rad': '2.646442747', 'sx': '0.994999994', 'sy': '0.982692301', 'sz': '1.170689637', 'threshold_x': '3716.901902466', 'threshold_z': '3026.135867310', 'outward_x': '-0.475163559', 'outward_z': '-0.879897490', 'shell_width': '16.556799895', 'shell_depth': '11.987861880', 'ground_storey_height': '3.672321130', 'upper_storey_height': '3.056173057', 'storeys': '3', 'door_width': '2.248699986', 'door_height': '2.694542290', 'door_local_x': '0.000000000', 'door_local_z': '5.993930940', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=361
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
