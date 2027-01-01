"""E07406 — Maison-atelier de cahiers à couverture barrée et insigne en croix ; invention non canonique, recette métier v73."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v73 import construire_candidat,run
ROW={'origin': 'E07406', 'entrance_id': '107406', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+07_+10', 'plan_x': '-992.470000000', 'plan_z': '2933.150000000', 'game_x': '1841.530029297', 'game_y': '0.459399968', 'game_z': '2715.149902344', 'angle_rad': '2.708052862', 'sx': '0.895000024', 'sy': '1.009541988', 'sz': '1.106034490', 'threshold_x': '1839.151127319', 'threshold_z': '2710.010911865', 'outward_x': '-0.420085733', 'outward_z': '-0.907484422', 'shell_width': '14.892800393', 'shell_depth': '11.325793174', 'ground_storey_height': '3.625265280', 'upper_storey_height': '3.139675584', 'storeys': '3', 'door_width': '2.022700053', 'door_height': '2.768164132', 'door_local_x': '0.000000000', 'door_local_z': '5.662896587', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=166
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
