"""E08343 — Maison-atelier de pains ovales à trois grains en surface ; invention non canonique, recette métier v66."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v66 import construire_candidat,run
ROW={'origin': 'E08343', 'entrance_id': '108343', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+02_+11', 'plan_x': '-2262.440000000', 'plan_z': '3104.500000000', 'game_x': '571.559997559', 'game_y': '0.244000003', 'game_z': '2886.500000000', 'angle_rad': '-2.847853744', 'sx': '0.813888879', 'sy': '1.138818264', 'sz': '1.031034504', 'threshold_x': '573.088412323', 'threshold_z': '2881.447208862', 'outward_x': '0.289533005', 'outward_z': '-0.957168031', 'shell_width': '13.543110951', 'shell_depth': '10.557793325', 'ground_storey_height': '4.089496386', 'upper_storey_height': '3.541724801', 'storeys': '3', 'door_width': '1.839388867', 'door_height': '3.122639680', 'door_local_x': '0.000000000', 'door_local_z': '5.278896662', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=199
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
