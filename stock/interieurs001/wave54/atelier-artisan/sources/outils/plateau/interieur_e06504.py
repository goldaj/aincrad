"""E06504 — Maison-atelier de bols hexagonaux à pied rond ; invention non canonique, recette métier v54."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v54 import construire_candidat,run
ROW={'origin': 'E06504', 'entrance_id': '106504', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+08_+10', 'plan_x': '-781.710000000', 'plan_z': '2778.350000000', 'game_x': '2052.290039062', 'game_y': '0.639999986', 'game_z': '2560.350097656', 'angle_rad': '0.384845090', 'sx': '1.263333332', 'sy': '1.052781582', 'sz': '0.961206912', 'threshold_x': '2050.442476654', 'threshold_z': '2564.911510620', 'outward_x': '-0.375415562', 'outward_z': '0.926856599', 'shell_width': '21.021866644', 'shell_depth': '9.842758776', 'ground_storey_height': '3.934244771', 'upper_storey_height': '3.274150720', 'storeys': '3', 'door_width': '2.855133330', 'door_height': '2.886727098', 'door_local_x': '0.000000000', 'door_local_z': '4.921379388', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=93
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
