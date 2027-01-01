"""E07449 — Maison-atelier de porte-registres à deux appuis en X ; invention non canonique, recette métier v64."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v64 import construire_candidat,run
ROW={'origin': 'E07449', 'entrance_id': '107449', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+16_+10', 'plan_x': '1324.710000000', 'plan_z': '2939.480000000', 'game_x': '4158.709960938', 'game_y': '0.449999988', 'game_z': '2721.479980469', 'angle_rad': '-0.116238932', 'sx': '0.901111085', 'sy': '1.049123645', 'sz': '1.231896591', 'threshold_x': '4159.441466064', 'threshold_z': '2727.744728394', 'outward_x': '0.115977349', 'outward_z': '0.993251859', 'shell_width': '14.994488456', 'shell_depth': '12.614621090', 'ground_storey_height': '3.920575061', 'upper_storey_height': '3.262774535', 'storeys': '3', 'door_width': '2.036511052', 'door_height': '2.876697034', 'door_local_x': '0.000000000', 'door_local_z': '6.307310545', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=231
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
