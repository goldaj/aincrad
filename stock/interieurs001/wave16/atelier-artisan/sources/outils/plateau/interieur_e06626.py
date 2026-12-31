"""E06626 — Atelier des repriseurs de petits coussins de selle ; invention non canonique, recette métier v16."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v16 import construire_candidat,run
ROW={'origin': 'E06626', 'entrance_id': '106626', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+12_+10', 'plan_x': '309.680000000', 'plan_z': '2798.480000000', 'game_x': '3143.679931641', 'game_y': '0.620000005', 'game_z': '2580.479980469', 'angle_rad': '-0.493230021', 'sx': '1.240555563', 'sy': '1.014151692', 'sz': '1.211206906', 'threshold_x': '3146.616119690', 'threshold_z': '2585.942205811', 'outward_x': '0.473473382', 'outward_z': '0.880808127', 'shell_width': '20.642844564', 'shell_depth': '12.402758717', 'ground_storey_height': '4.088045472', 'upper_storey_height': '3.154011763', 'storeys': '2', 'door_width': '2.803655572', 'door_height': '2.780803941', 'door_local_x': '0.000000000', 'door_local_z': '6.201379358', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=129
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
