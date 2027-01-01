"""E07685 — Maison-atelier de montage des petits carnets à page visible ; invention non canonique, recette métier v35."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v35 import construire_candidat,run
ROW={'origin': 'E07685', 'entrance_id': '107685', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+07_+10', 'plan_x': '-825.540000000', 'plan_z': '2982.110000000', 'game_x': '2008.459960938', 'game_y': '0.393559992', 'game_z': '2764.110107422', 'angle_rad': '0.442615507', 'sx': '1.215555593', 'sy': '1.066367865', 'sz': '0.841379297', 'threshold_x': '2006.614884796', 'threshold_z': '2768.002840271', 'outward_x': '-0.428304390', 'outward_z': '0.903634522', 'shell_width': '20.226845067', 'shell_depth': '8.615723998', 'ground_storey_height': '3.985016710', 'upper_storey_height': '3.316404059', 'storeys': '3', 'door_width': '2.747155640', 'door_height': '2.923980685', 'door_local_x': '0.000000000', 'door_local_z': '4.307861999', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=154
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
