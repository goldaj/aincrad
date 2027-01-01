"""E09009 — Maison-atelier de figurines de chouettes à yeux ronds ; invention non canonique, recette métier v60."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v60 import construire_candidat,run
ROW={'origin': 'E09009', 'entrance_id': '109009', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+03_+11', 'plan_x': '-1860.440000000', 'plan_z': '3208.780000000', 'game_x': '973.559997559', 'game_y': '0.109999999', 'game_z': '2990.780029297', 'angle_rad': '2.646791808', 'sx': '0.816666656', 'sy': '1.118106365', 'sz': '1.037931023', 'threshold_x': '971.036512451', 'threshold_z': '2986.103190918', 'outward_x': '-0.474856392', 'outward_z': '-0.880063297', 'shell_width': '13.589333159', 'shell_depth': '10.628413675', 'ground_storey_height': '4.178363487', 'upper_storey_height': '3.477310796', 'storeys': '3', 'door_width': '1.845666643', 'door_height': '3.065847653', 'door_local_x': '0.000000000', 'door_local_z': '5.314206837', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=338
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
