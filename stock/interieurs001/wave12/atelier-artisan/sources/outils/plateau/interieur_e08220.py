"""E08220 — Atelier des porte-cartes à couture visible ; invention non canonique, recette métier v12."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v12 import construire_candidat,run
ROW={'origin': 'E08220', 'entrance_id': '108220', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+03_+11', 'plan_x': '-1907.100000000', 'plan_z': '3082.300000000', 'game_x': '926.900024414', 'game_y': '0.269999981', 'game_z': '2864.300048828', 'angle_rad': '0.605280156', 'sx': '1.032777772', 'sy': '0.987198412', 'sz': '1.259482725', 'threshold_x': '923.230846863', 'threshold_z': '2869.602968140', 'outward_x': '-0.568992483', 'outward_z': '0.822342723', 'shell_width': '17.185422122', 'shell_depth': '12.897103105', 'ground_storey_height': '3.779982721', 'upper_storey_height': '3.070187063', 'storeys': '2', 'door_width': '2.334077764', 'door_height': '2.706898047', 'door_local_x': '0.000000000', 'door_local_z': '6.448551553', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=303
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
