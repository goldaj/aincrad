"""E06565 — Maison-atelier de couture des petits coussins à bourrelet latéral ; invention non canonique, recette métier v34."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v34 import construire_candidat,run
ROW={'origin': 'E06565', 'entrance_id': '106565', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+16_+10', 'plan_x': '1383.820000000', 'plan_z': '2788.300000000', 'game_x': '4217.819824219', 'game_y': '0.629999995', 'game_z': '2570.300048828', 'angle_rad': '3.060958444', 'sx': '1.374444479', 'sy': '0.952113450', 'sz': '0.888793112', 'threshold_x': '4217.453286018', 'threshold_z': '2565.764213867', 'outward_x': '-0.080546859', 'outward_z': '-0.996750823', 'shell_width': '22.870756139', 'shell_depth': '9.101241464', 'ground_storey_height': '3.837969315', 'upper_storey_height': '2.961072828', 'storeys': '2', 'door_width': '3.106244524', 'door_height': '2.610695079', 'door_local_x': '0.000000000', 'door_local_z': '4.550620732', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=165
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
