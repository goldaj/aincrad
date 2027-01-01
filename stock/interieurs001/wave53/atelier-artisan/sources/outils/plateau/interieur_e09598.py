"""E09598 — Maison-atelier de supports pour tabliers à deux crochets ; invention non canonique, recette métier v53."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v53 import construire_candidat,run
ROW={'origin': 'E09598', 'entrance_id': '109598', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+04_+12', 'plan_x': '-1615.920000000', 'plan_z': '3292.830000000', 'game_x': '1218.079956055', 'game_y': '0.010000000', 'game_z': '3074.830078125', 'angle_rad': '2.878746073', 'sx': '0.956111130', 'sy': '1.044224143', 'sz': '0.884482734', 'threshold_x': '1216.903300552', 'threshold_z': '3070.457062988', 'outward_x': '-0.259830414', 'outward_z': '-0.965654263', 'shell_width': '15.909689198', 'shell_depth': '9.057103192', 'ground_storey_height': '3.998334244', 'upper_storey_height': '3.247537085', 'storeys': '2', 'door_width': '2.160811153', 'door_height': '2.863262600', 'door_local_x': '0.000000000', 'door_local_z': '4.528551596', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=389
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
