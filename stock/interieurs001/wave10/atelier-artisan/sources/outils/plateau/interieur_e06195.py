"""E06195 — Atelier des plats de couleur bicolore ; invention non canonique, recette métier v10."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v10 import construire_candidat,run
ROW={'origin': 'E06195', 'entrance_id': '106195', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+13_+09', 'plan_x': '586.930000000', 'plan_z': '2726.600000000', 'game_x': '3420.929931641', 'game_y': '0.709999979', 'game_z': '2508.600097656', 'angle_rad': '0.678583970', 'sx': '0.842222229', 'sy': '1.025766253', 'sz': '1.014655174', 'threshold_x': '3417.669053345', 'threshold_z': '2512.644236145', 'outward_x': '-0.627691327', 'outward_z': '0.778462329', 'shell_width': '14.014577884', 'shell_depth': '10.390068985', 'ground_storey_height': '3.683526616', 'upper_storey_height': '3.190133048', 'storeys': '3', 'door_width': '1.903422237', 'door_height': '2.812651067', 'door_local_x': '0.000000000', 'door_local_z': '5.195034492', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=161
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
