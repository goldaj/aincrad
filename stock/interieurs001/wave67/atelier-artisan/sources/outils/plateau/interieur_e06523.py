"""E06523 — Maison-atelier de pots à deux épaules et filet bleu ; invention non canonique, recette métier v67."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v67 import construire_candidat,run
ROW={'origin': 'E06523', 'entrance_id': '106523', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+19_+10', 'plan_x': '2062.100000000', 'plan_z': '2781.480000000', 'game_x': '4896.100097656', 'game_y': '0.639999986', 'game_z': '2563.479980469', 'angle_rad': '-2.904227875', 'sx': '0.893888888', 'sy': '1.002105236', 'sz': '1.166379327', 'threshold_x': '4897.504333954', 'threshold_z': '2557.675563354', 'outward_x': '0.235142113', 'outward_z': '-0.971961001', 'shell_width': '14.874311090', 'shell_depth': '11.943724313', 'ground_storey_height': '3.598559903', 'upper_storey_height': '3.116547284', 'storeys': '3', 'door_width': '2.020188886', 'door_height': '2.747772557', 'door_local_x': '0.000000000', 'door_local_z': '5.971862156', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=90
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
