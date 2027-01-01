"""E09107 — Maison-atelier de sculpture de petites souris à queue spiralée ; invention non canonique, recette métier v30."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v30 import construire_candidat,run
ROW={'origin': 'E09107', 'entrance_id': '109107', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+17_+11', 'plan_x': '1728.550000000', 'plan_z': '3223.190000000', 'game_x': '4562.549804688', 'game_y': '0.099239998', 'game_z': '3005.189941406', 'angle_rad': '-2.745228386', 'sx': '0.706666665', 'sy': '1.047193289', 'sz': '0.921551747', 'threshold_x': '4564.371402130', 'threshold_z': '3000.837406311', 'outward_x': '0.386067045', 'outward_z': '-0.922470724', 'shell_width': '11.758933313', 'shell_depth': '9.436689885', 'ground_storey_height': '3.760471100', 'upper_storey_height': '3.256771128', 'storeys': '3', 'door_width': '1.597066664', 'door_height': '2.871403998', 'door_local_x': '0.000000000', 'door_local_z': '4.718344943', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=350
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
