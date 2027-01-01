"""E09594 — Maison-atelier de montage des plateaux de repas avec petits bols à deux tailles ; invention non canonique, recette métier v46."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v46 import construire_candidat,run
ROW={'origin': 'E09594', 'entrance_id': '109594', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+20_+12', 'plan_x': '2295.410000000', 'plan_z': '3292.160000000', 'game_x': '5129.410156250', 'game_y': '0.010000000', 'game_z': '3074.159912109', 'angle_rad': '2.667037626', 'sx': '0.877222220', 'sy': '1.054831028', 'sz': '1.226724141', 'threshold_x': '5126.540177917', 'threshold_z': '3068.573140259', 'outward_x': '-0.456942692', 'outward_z': '-0.889496136', 'shell_width': '14.596977745', 'shell_depth': '12.561655200', 'ground_storey_height': '4.038948006', 'upper_storey_height': '3.280524497', 'storeys': '2', 'door_width': '1.982522218', 'door_height': '2.892346679', 'door_local_x': '0.000000000', 'door_local_z': '6.280827600', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=396
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
