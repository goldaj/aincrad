"""E06674 — Maison-atelier de préparation des plis à ceinture ; invention non canonique, recette métier v32."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v32 import construire_candidat,run
ROW={'origin': 'E06674', 'entrance_id': '106674', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+03_+10', 'plan_x': '-1841.040000000', 'plan_z': '2806.570000000', 'game_x': '992.960021973', 'game_y': '0.610000014', 'game_z': '2588.570068359', 'angle_rad': '-2.493377364', 'sx': '1.227777784', 'sy': '1.027574062', 'sz': '0.858620719', 'threshold_x': '995.614254761', 'threshold_z': '2585.065631409', 'outward_x': '0.603764663', 'outward_z': '-0.797162613', 'shell_width': '20.430222331', 'shell_depth': '8.792276164', 'ground_storey_height': '4.142151045', 'upper_storey_height': '3.195755334', 'storeys': '2', 'door_width': '2.774777793', 'door_height': '2.817608079', 'door_local_x': '0.000000000', 'door_local_z': '4.396138082', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=221
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
