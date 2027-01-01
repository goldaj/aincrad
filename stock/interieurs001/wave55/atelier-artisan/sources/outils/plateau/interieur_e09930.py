"""E09930 — Maison-atelier de maquettes de belvédères à rambardes ; invention non canonique, recette métier v55."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v55 import construire_candidat,run
ROW={'origin': 'E09930', 'entrance_id': '109930', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+13_+12', 'plan_x': '675.110000000', 'plan_z': '3343.840000000', 'game_x': '3509.110107422', 'game_y': '-0.053359997', 'game_z': '3125.840087891', 'angle_rad': '-2.877349798', 'sx': '1.243888837', 'sy': '1.062171817', 'sz': '0.844827592', 'threshold_x': '3510.239839401', 'threshold_z': '3121.664707031', 'outward_x': '0.261178479', 'outward_z': '-0.965290527', 'shell_width': '20.698310244', 'shell_depth': '8.651034543', 'ground_storey_height': '4.067055887', 'upper_storey_height': '3.303354350', 'storeys': '2', 'door_width': '2.811188771', 'door_height': '2.912475122', 'door_local_x': '0.000000000', 'door_local_z': '4.325517272', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=355
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
