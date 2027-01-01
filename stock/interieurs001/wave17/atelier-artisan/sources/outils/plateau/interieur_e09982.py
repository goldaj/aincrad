"""E09982 — Atelier des plateaux de chevet à séparation ; invention non canonique, recette métier v17."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v17 import construire_candidat,run
ROW={'origin': 'E09982', 'entrance_id': '109982', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+05_+12', 'plan_x': '-1490.100000000', 'plan_z': '3351.410000000', 'game_x': '1343.900024414', 'game_y': '-0.059999999', 'game_z': '3133.409912109', 'angle_rad': '2.845759355', 'sx': '1.049999983', 'sy': '0.992975533', 'sz': '1.100862110', 'threshold_x': '1342.256800842', 'threshold_z': '3128.018346558', 'outward_x': '-0.291537051', 'outward_z': '-0.956559537', 'shell_width': '17.471999722', 'shell_depth': '11.272828005', 'ground_storey_height': '4.002684374', 'upper_storey_height': '3.088153908', 'storeys': '2', 'door_width': '2.372999962', 'door_height': '2.722738912', 'door_local_x': '0.000000000', 'door_local_z': '5.636414002', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=407
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
