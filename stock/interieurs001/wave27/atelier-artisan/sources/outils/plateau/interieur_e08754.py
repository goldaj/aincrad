"""E08754 — Maison-atelier de préparation des petits plateaux de fromages ; invention non canonique, recette métier v27."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v27 import construire_candidat,run
ROW={'origin': 'E08754', 'entrance_id': '108754', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+08_+11', 'plan_x': '-720.670000000', 'plan_z': '3171.060000000', 'game_x': '2113.330078125', 'game_y': '0.159999996', 'game_z': '2953.060058594', 'angle_rad': '-2.802475181', 'sx': '1.125555533', 'sy': '1.030511260', 'sz': '1.035344855', 'threshold_x': '2115.093470612', 'threshold_z': '2948.060990295', 'outward_x': '0.332654956', 'outward_z': '-0.943048610', 'shell_width': '18.729244074', 'shell_depth': '10.601931317', 'ground_storey_height': '3.945827615', 'upper_storey_height': '3.204890019', 'storeys': '2', 'door_width': '2.543755505', 'door_height': '2.825661875', 'door_local_x': '0.000000000', 'door_local_z': '5.300965659', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=244
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
