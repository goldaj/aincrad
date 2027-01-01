"""E05336 — Maison-atelier de tournage de petites coupes à collerette striée ; invention non canonique, recette métier v59."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v59 import construire_candidat,run
ROW={'origin': 'E05336', 'entrance_id': '105336', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+19_+09', 'plan_x': '2078.270000000', 'plan_z': '2587.650000000', 'game_x': '4912.270019531', 'game_y': '0.879999995', 'game_z': '2369.649902344', 'angle_rad': '0.212755639', 'sx': '1.044444461', 'sy': '1.071269751', 'sz': '0.897413764', 'threshold_x': '4911.299816971', 'threshold_z': '2374.141061707', 'outward_x': '-0.211154205', 'outward_z': '0.977452762', 'shell_width': '17.379555838', 'shell_depth': '9.189516947', 'ground_storey_height': '3.846929674', 'upper_storey_height': '3.331648924', 'storeys': '3', 'door_width': '2.360444483', 'door_height': '2.937421656', 'door_local_x': '0.000000000', 'door_local_z': '4.594758474', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=23
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
