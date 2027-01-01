"""E06581 — Maison-atelier de tressage des petits cordons sur planche ; invention non canonique, recette métier v28."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v28 import construire_candidat,run
ROW={'origin': 'E06581', 'entrance_id': '106581', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+15_+10', 'plan_x': '1104.240000000', 'plan_z': '2790.540000000', 'game_x': '3938.239990234', 'game_y': '0.629999995', 'game_z': '2572.540039062', 'angle_rad': '2.970026789', 'sx': '1.318888938', 'sy': '0.975818336', 'sz': '1.254310374', 'threshold_x': '3937.143579712', 'threshold_z': '2566.212254639', 'outward_x': '-0.170725433', 'outward_z': '-0.985318642', 'shell_width': '21.946311921', 'shell_depth': '12.844138235', 'ground_storey_height': '3.933523712', 'upper_storey_height': '3.034795025', 'storeys': '2', 'door_width': '2.980688999', 'door_height': '2.675693877', 'door_local_x': '0.000000000', 'door_local_z': '6.422069117', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=192
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
