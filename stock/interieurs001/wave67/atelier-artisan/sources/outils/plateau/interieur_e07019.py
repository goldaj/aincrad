"""E07019 — Maison-atelier de cadres à tissage à lignes obliques ; invention non canonique, recette métier v67."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v67 import construire_candidat,run
ROW={'origin': 'E07019', 'entrance_id': '107019', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+15_+10', 'plan_x': '1129.430000000', 'plan_z': '2865.800000000', 'game_x': '3963.429931641', 'game_y': '0.538799942', 'game_z': '2647.800048828', 'angle_rad': '-0.161442966', 'sx': '0.975555531', 'sy': '1.010163903', 'sz': '0.844827569', 'threshold_x': '3964.125226364', 'threshold_z': '2652.069318542', 'outward_x': '0.160742575', 'outward_z': '0.986996365', 'shell_width': '16.233244044', 'shell_depth': '8.651034307', 'ground_storey_height': '3.774982506', 'upper_storey_height': '3.141609739', 'storeys': '3', 'door_width': '2.204755501', 'door_height': '2.769869423', 'door_local_x': '0.000000000', 'door_local_z': '4.325517154', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=145
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
