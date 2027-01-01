"""E09121 — Maison-atelier de montage des étuis à deux sangles ; invention non canonique, recette métier v25."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v25 import construire_candidat,run
ROW={'origin': 'E09121', 'entrance_id': '109121', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+13_+11', 'plan_x': '736.370000000', 'plan_z': '3225.350000000', 'game_x': '3570.370117188', 'game_y': '0.090599999', 'game_z': '3007.350097656', 'angle_rad': '-0.218166157', 'sx': '0.950555538', 'sy': '1.057968855', 'sz': '0.934482735', 'threshold_x': '3571.405683746', 'threshold_z': '3012.021236267', 'outward_x': '0.216439614', 'outward_z': '0.976296007', 'shell_width': '15.817244160', 'shell_depth': '9.569103201', 'ground_storey_height': '4.050962745', 'upper_storey_height': '3.290283139', 'storeys': '2', 'door_width': '2.148255517', 'door_height': '2.900950600', 'door_local_x': '0.000000000', 'door_local_z': '4.784551601', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=245
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
