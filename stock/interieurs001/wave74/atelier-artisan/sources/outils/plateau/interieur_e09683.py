"""E09683 — Maison-atelier de porte-linges à tablette et deux traverses ; invention non canonique, recette métier v74."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v74 import construire_candidat,run
ROW={'origin': 'E09683', 'entrance_id': '109683', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+03_+12', 'plan_x': '-1889.840000000', 'plan_z': '3305.440000000', 'game_x': '944.159973145', 'game_y': '-0.009760000', 'game_z': '3087.439941406', 'angle_rad': '2.587101544', 'sx': '0.814999988', 'sy': '1.101478577', 'sz': '1.261206868', 'threshold_x': '940.760093689', 'threshold_z': '3081.950081177', 'outward_x': '-0.526510726', 'outward_z': '-0.850168486', 'shell_width': '13.561599801', 'shell_depth': '12.914758326', 'ground_storey_height': '3.955409569', 'upper_storey_height': '3.425598373', 'storeys': '3', 'door_width': '1.841899973', 'door_height': '3.020254257', 'door_local_x': '0.000000000', 'door_local_z': '6.457379163', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=377
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
