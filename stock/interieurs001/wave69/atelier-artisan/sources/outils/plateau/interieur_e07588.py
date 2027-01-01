"""E07588 — Maison-atelier de porte-registres à deux jambes obliques ; invention non canonique, recette métier v69."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v69 import construire_candidat,run
ROW={'origin': 'E07588', 'entrance_id': '107588', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+08_+10', 'plan_x': '-785.500000000', 'plan_z': '2964.720000000', 'game_x': '2048.500000000', 'game_y': '0.413120002', 'game_z': '2746.719970703', 'angle_rad': '-2.719048462', 'sx': '1.386111151', 'sy': '1.062397718', 'sz': '1.119827605', 'threshold_x': '2050.851213531', 'threshold_z': '2741.490724487', 'outward_x': '0.410082204', 'outward_z': '-0.912048566', 'shell_width': '23.064889561', 'shell_depth': '11.467034674', 'ground_storey_height': '3.815070207', 'upper_storey_height': '3.304056904', 'storeys': '3', 'door_width': '3.132611202', 'door_height': '2.913094544', 'door_local_x': '0.000000000', 'door_local_z': '5.733517337', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=176
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
