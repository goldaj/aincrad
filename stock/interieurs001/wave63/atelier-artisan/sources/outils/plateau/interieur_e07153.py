"""E07153 — Maison-atelier de présentoirs à tablettes sur équerres croisées ; invention non canonique, recette métier v63."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v63 import construire_candidat,run
ROW={'origin': 'E07153', 'entrance_id': '107153', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+20_+10', 'plan_x': '2441.230000000', 'plan_z': '2890.170000000', 'game_x': '5275.229980469', 'game_y': '0.509999990', 'game_z': '2672.169921875', 'angle_rad': '0.274016698', 'sx': '0.956111093', 'sy': '1.114623666', 'sz': '0.958620679', 'threshold_x': '5273.901836090', 'threshold_z': '2676.894945679', 'outward_x': '-0.270600451', 'outward_z': '0.962691745', 'shell_width': '15.909688590', 'shell_depth': '9.816275757', 'ground_storey_height': '4.165348639', 'upper_storey_height': '3.466479601', 'storeys': '3', 'door_width': '2.160811071', 'door_height': '3.056298092', 'door_local_x': '0.000000000', 'door_local_z': '4.908137879', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=226
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
