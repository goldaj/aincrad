"""E06084 — Maison-atelier de pots à lèvre rentrée et pied évasé ; invention non canonique, recette métier v66."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v66 import construire_candidat,run
ROW={'origin': 'E06084', 'entrance_id': '106084', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+13_+09', 'plan_x': '508.280000000', 'plan_z': '2708.790000000', 'game_x': '3342.280029297', 'game_y': '0.729999959', 'game_z': '2490.790039062', 'angle_rad': '0.656418342', 'sx': '1.146111117', 'sy': '0.991305351', 'sz': '0.890517248', 'threshold_x': '3339.497473450', 'threshold_z': '2494.401957092', 'outward_x': '-0.610283443', 'outward_z': '0.792183135', 'shell_width': '19.071288984', 'shell_depth': '9.118896621', 'ground_storey_height': '3.559777516', 'upper_storey_height': '3.082959642', 'storeys': '3', 'door_width': '2.590211124', 'door_height': '2.718159273', 'door_local_x': '0.000000000', 'door_local_z': '4.559448311', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=136
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
