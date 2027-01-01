"""E06683 — Maison-atelier de bourses à cordon en trois boucles ; invention non canonique, recette métier v57."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v57 import construire_candidat,run
ROW={'origin': 'E06683', 'entrance_id': '106683', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+18_+10', 'plan_x': '1834.650000000', 'plan_z': '2807.970000000', 'game_x': '4668.649902344', 'game_y': '0.610000014', 'game_z': '2589.969970703', 'angle_rad': '-2.913478106', 'sx': '1.346666638', 'sy': '1.065291762', 'sz': '0.991379338', 'threshold_x': '4669.797764435', 'threshold_z': '2585.025601196', 'outward_x': '0.226141318', 'outward_z': '-0.974094505', 'shell_width': '22.408532857', 'shell_depth': '10.151724425', 'ground_storey_height': '4.079002158', 'upper_storey_height': '3.313057381', 'storeys': '2', 'door_width': '3.043466602', 'door_height': '2.921030012', 'door_local_x': '0.000000000', 'door_local_z': '5.075862212', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=186
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
