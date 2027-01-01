"""E08113 — Maison-atelier de petits étuis à bride et boucle en coin ; invention non canonique, recette métier v63."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v63 import construire_candidat,run
ROW={'origin': 'E08113', 'entrance_id': '108113', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+02_+11', 'plan_x': '-2171.550000000', 'plan_z': '3063.470000000', 'game_x': '662.450012207', 'game_y': '0.298119992', 'game_z': '2845.469970703', 'angle_rad': '-0.023387413', 'sx': '0.949999971', 'sy': '1.011388063', 'sz': '0.912068944', 'threshold_x': '662.559216623', 'threshold_z': '2850.138486633', 'outward_x': '0.023385281', 'outward_z': '0.999726527', 'shell_width': '15.807999515', 'shell_depth': '9.339585985', 'ground_storey_height': '3.631894536', 'upper_storey_height': '3.145416877', 'storeys': '3', 'door_width': '2.146999934', 'door_height': '2.773226070', 'door_local_x': '0.000000000', 'door_local_z': '4.669792993', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=293
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
