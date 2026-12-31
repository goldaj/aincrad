"""E06280 — Atelier des petits pots à couvercle nervuré ; invention non canonique, recette métier v15."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v15 import construire_candidat,run
ROW={'origin': 'E06280', 'entrance_id': '106280', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+02_+09', 'plan_x': '-2290.870000000', 'plan_z': '2741.530000000', 'game_x': '543.130004883', 'game_y': '0.689999998', 'game_z': '2523.530029297', 'angle_rad': '-2.787465335', 'sx': '1.059444423', 'sy': '1.054645300', 'sz': '1.251724173', 'threshold_x': '545.352406616', 'threshold_z': '2517.518872681', 'outward_x': '0.346771966', 'outward_z': '-0.937949467', 'shell_width': '17.629155199', 'shell_depth': '12.817655531', 'ground_storey_height': '4.038236853', 'upper_storey_height': '3.279946883', 'storeys': '2', 'door_width': '2.394344396', 'door_height': '2.891837412', 'door_local_x': '0.000000000', 'door_local_z': '6.408827766', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=149
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
