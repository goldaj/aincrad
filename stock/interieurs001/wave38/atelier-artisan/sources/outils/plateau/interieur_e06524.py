"""E06524 — Maison-atelier de tressage des rubans à bords ondulés ; invention non canonique, recette métier v38."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v38 import construire_candidat,run
ROW={'origin': 'E06524', 'entrance_id': '106524', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+07_+10', 'plan_x': '-819.160000000', 'plan_z': '2781.700000000', 'game_x': '2014.839965820', 'game_y': '0.639999986', 'game_z': '2563.699951172', 'angle_rad': '-2.765125128', 'sx': '1.297777741', 'sy': '1.117558002', 'sz': '1.245689631', 'threshold_x': '2017.184733582', 'threshold_z': '2557.768672485', 'outward_x': '0.367637678', 'outward_z': '-0.929969106', 'shell_width': '21.595021615', 'shell_depth': '12.755861823', 'ground_storey_height': '4.176314255', 'upper_storey_height': '3.475605388', 'storeys': '3', 'door_width': '2.932977695', 'door_height': '3.064344043', 'door_local_x': '0.000000000', 'door_local_z': '6.377930911', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=135
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
