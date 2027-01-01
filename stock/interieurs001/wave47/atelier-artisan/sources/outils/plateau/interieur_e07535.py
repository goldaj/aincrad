"""E07535 — Maison-atelier de montage de pots à support radial ; invention non canonique, recette métier v47."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v47 import construire_candidat,run
ROW={'origin': 'E07535', 'entrance_id': '107535', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+02_+10', 'plan_x': '-2132.320000000', 'plan_z': '2954.240000000', 'game_x': '701.679992676', 'game_y': '0.425039977', 'game_z': '2736.239990234', 'angle_rad': '3.085567584', 'sx': '1.290555581', 'sy': '1.099734306', 'sz': '1.125862030', 'threshold_x': '701.357209930', 'threshold_z': '2730.484620972', 'outward_x': '-0.055995765', 'outward_z': '-0.998431006', 'shell_width': '21.474844867', 'shell_depth': '11.528827182', 'ground_storey_height': '4.109707103', 'upper_storey_height': '3.420173693', 'storeys': '3', 'door_width': '2.916655613', 'door_height': '3.015471468', 'door_local_x': '0.000000000', 'door_local_z': '5.764413591', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=231
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
