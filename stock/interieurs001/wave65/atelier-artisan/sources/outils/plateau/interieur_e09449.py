"""E09449 — Maison-atelier de plateaux de collation à coupe et pâtisserie ronde ; invention non canonique, recette métier v65."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v65 import construire_candidat,run
ROW={'origin': 'E09449', 'entrance_id': '109449', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+16_+11', 'plan_x': '1359.750000000', 'plan_z': '3272.320000000', 'game_x': '4193.750000000', 'game_y': '0.032720000', 'game_z': '3054.320068359', 'angle_rad': '-2.782054824', 'sx': '1.427777806', 'sy': '1.126405716', 'sz': '0.826724138', 'threshold_x': '4195.239284973', 'threshold_z': '3050.357889709', 'outward_x': '0.351841652', 'outward_z': '-0.936059535', 'shell_width': '23.758222687', 'shell_depth': '8.465655175', 'ground_storey_height': '4.044922926', 'upper_storey_height': '3.503121777', 'storeys': '3', 'door_width': '3.226777841', 'door_height': '3.088604473', 'door_local_x': '0.000000000', 'door_local_z': '4.232827587', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=348
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
