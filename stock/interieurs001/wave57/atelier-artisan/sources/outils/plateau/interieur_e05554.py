"""E05554 — Maison-atelier de supports pour trois porte-clefs ; invention non canonique, recette métier v57."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v57 import construire_candidat,run
ROW={'origin': 'E05554', 'entrance_id': '105554', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+15_+09', 'plan_x': '1187.450000000', 'plan_z': '2620.930000000', 'game_x': '4021.449951172', 'game_y': '0.839999974', 'game_z': '2402.929931641', 'angle_rad': '-0.084473931', 'sx': '0.900000024', 'sy': '1.077063441', 'sz': '1.079310352', 'threshold_x': '4021.916204987', 'threshold_z': '2408.436295776', 'outward_x': '0.084373502', 'outward_z': '0.996434199', 'shell_width': '14.976000396', 'shell_depth': '11.052138004', 'ground_storey_height': '4.124075917', 'upper_storey_height': '3.349667302', 'storeys': '2', 'door_width': '2.034000054', 'door_height': '2.953307956', 'door_local_x': '0.000000000', 'door_local_z': '5.526069002', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=58
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
