"""E05925 — Maison-atelier de pots à une épaule et trois filets de glaçure ; invention non canonique, recette métier v65."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v65 import construire_candidat,run
ROW={'origin': 'E05925', 'entrance_id': '105925', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+08_+09', 'plan_x': '-698.370000000', 'plan_z': '2682.760000000', 'game_x': '2135.629882812', 'game_y': '0.769999981', 'game_z': '2464.760009766', 'angle_rad': '0.394444419', 'sx': '1.312777777', 'sy': '1.049762130', 'sz': '0.912068938', 'threshold_x': '2133.835303192', 'threshold_z': '2469.071210327', 'outward_x': '-0.384295330', 'outward_z': '0.923210214', 'shell_width': '21.844622208', 'shell_depth': '9.339585921', 'ground_storey_height': '3.769695808', 'upper_storey_height': '3.264760224', 'storeys': '3', 'door_width': '2.966877776', 'door_height': '2.878447760', 'door_local_x': '0.000000000', 'door_local_z': '4.669792961', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=74
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
