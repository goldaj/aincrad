"""E07721 — Maison-atelier de supports pour livres à cadre en H ; invention non canonique, recette métier v61."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v61 import construire_candidat,run
ROW={'origin': 'E07721', 'entrance_id': '107721', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+14_+10', 'plan_x': '839.500000000', 'plan_z': '2990.730000000', 'game_x': '3673.500000000', 'game_y': '0.379999995', 'game_z': '2772.729980469', 'angle_rad': '2.964616272', 'sx': '1.378333352', 'sy': '1.084946156', 'sz': '1.243103454', 'threshold_x': '3672.379470978', 'threshold_z': '2766.464703979', 'outward_x': '-0.176053992', 'outward_z': '-0.984380512', 'shell_width': '22.935466972', 'shell_depth': '12.729379368', 'ground_storey_height': '4.054443783', 'upper_storey_height': '3.374182544', 'storeys': '3', 'door_width': '3.115033375', 'door_height': '2.974922359', 'door_local_x': '0.000000000', 'door_local_z': '6.364689684', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=212
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
