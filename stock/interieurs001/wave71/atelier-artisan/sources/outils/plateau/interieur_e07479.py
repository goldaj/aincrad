"""E07479 — Maison-atelier de jardinières à casiers en deux losanges fermés ; invention non canonique, recette métier v71."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v71 import construire_candidat,run
ROW={'origin': 'E07479', 'entrance_id': '107479', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+07_+10', 'plan_x': '-1020.200000000', 'plan_z': '2944.310000000', 'game_x': '1813.800048828', 'game_y': '0.439999998', 'game_z': '2726.310058594', 'angle_rad': '-0.348193169', 'sx': '1.257777814', 'sy': '0.980422854', 'sz': '0.924137916', 'threshold_x': '1815.414465942', 'threshold_z': '2730.757705688', 'outward_x': '0.341199961', 'outward_z': '0.939990738', 'shell_width': '20.929422817', 'shell_depth': '9.463172258', 'ground_storey_height': '3.663840207', 'upper_storey_height': '3.049115077', 'storeys': '3', 'door_width': '2.842577859', 'door_height': '2.688319467', 'door_local_x': '0.000000000', 'door_local_z': '4.731586129', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=175
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
