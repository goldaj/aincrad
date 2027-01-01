"""E07289 — Maison-atelier de tressage des rubans à boucle diagonale ; invention non canonique, recette métier v48."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v48 import construire_candidat,run
ROW={'origin': 'E07289', 'entrance_id': '107289', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+18_+10', 'plan_x': '1875.620000000', 'plan_z': '2913.640000000', 'game_x': '4709.620117188', 'game_y': '0.477440000', 'game_z': '2695.639892578', 'angle_rad': '-2.882062191', 'sx': '0.868888868', 'sy': '1.006084800', 'sz': '0.940517264', 'threshold_x': '4710.855890121', 'threshold_z': '2690.985710754', 'outward_x': '0.256626768', 'outward_z': '-0.966510580', 'shell_width': '14.458310771', 'shell_depth': '9.630896779', 'ground_storey_height': '3.852298698', 'upper_storey_height': '3.128923727', 'storeys': '2', 'door_width': '1.963688843', 'door_height': '2.758684521', 'door_local_x': '0.000000000', 'door_local_z': '4.815448390', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=135
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
