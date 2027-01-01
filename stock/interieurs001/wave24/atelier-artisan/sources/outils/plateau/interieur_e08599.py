"""E08599 — Maison-atelier de reprise des housses à deux pièces ; invention non canonique, recette métier v24."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v24 import construire_candidat,run
ROW={'origin': 'E08599', 'entrance_id': '108599', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+04_+11', 'plan_x': '-1739.950000000', 'plan_z': '3146.790000000', 'game_x': '1094.050048828', 'game_y': '0.189999998', 'game_z': '2928.790039062', 'angle_rad': '0.587652386', 'sx': '1.062777774', 'sy': '1.107813239', 'sz': '0.843103424', 'threshold_x': '1091.656838379', 'threshold_z': '2932.382580261', 'outward_x': '-0.554408764', 'outward_z': '0.832244509', 'shell_width': '17.684622160', 'shell_depth': '8.633379065', 'ground_storey_height': '3.978157342', 'upper_storey_height': '3.445299174', 'storeys': '3', 'door_width': '2.401877769', 'door_height': '3.037623902', 'door_local_x': '0.000000000', 'door_local_z': '4.316689532', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=305
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
