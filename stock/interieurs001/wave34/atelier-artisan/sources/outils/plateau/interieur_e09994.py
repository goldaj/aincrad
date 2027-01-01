"""E09994 — Maison-atelier de montage des plateaux de repas pour pain et soupe ; invention non canonique, recette métier v34."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v34 import construire_candidat,run
ROW={'origin': 'E09994', 'entrance_id': '109994', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+16_+12', 'plan_x': '1384.990000000', 'plan_z': '3353.570000000', 'game_x': '4218.990234375', 'game_y': '-0.062279999', 'game_z': '3135.570068359', 'angle_rad': '0.379260050', 'sx': '1.351666710', 'sy': '0.981004059', 'sz': '1.155172362', 'threshold_x': '4216.800496521', 'threshold_z': '3141.064260864', 'outward_x': '-0.370233203', 'outward_z': '0.928938844', 'shell_width': '22.491734061', 'shell_depth': '11.828964984', 'ground_storey_height': '3.954427363', 'upper_storey_height': '3.050922624', 'storeys': '2', 'door_width': '3.054766766', 'door_height': '2.689913131', 'door_local_x': '0.000000000', 'door_local_z': '5.914482492', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=322
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
