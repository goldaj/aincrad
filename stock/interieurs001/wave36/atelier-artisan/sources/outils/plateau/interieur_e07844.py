"""E07844 — Maison-atelier de montage des chevalets de notes à trois traverses ; invention non canonique, recette métier v36."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v36 import construire_candidat,run
ROW={'origin': 'E07844', 'entrance_id': '107844', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+18_+10', 'plan_x': '1802.750000000', 'plan_z': '3013.920000000', 'game_x': '4636.750000000', 'game_y': '0.356319994', 'game_z': '2795.919921875', 'angle_rad': '0.424289552', 'sx': '1.153333311', 'sy': '1.048925042', 'sz': '0.891379303', 'threshold_x': '4634.871179352', 'threshold_z': '2800.079112854', 'outward_x': '-0.411673432', 'outward_z': '0.911331435', 'shell_width': '19.191466297', 'shell_depth': '9.127724060', 'ground_storey_height': '3.766689826', 'upper_storey_height': '3.262156881', 'storeys': '3', 'door_width': '2.606533283', 'door_height': '2.876152466', 'door_local_x': '0.000000000', 'door_local_z': '4.563862030', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=238
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
