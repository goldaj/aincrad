"""E06347 — Maison-atelier de fabrication des petites cruches à lèvre courbe ; invention non canonique, recette métier v29."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v29 import construire_candidat,run
ROW={'origin': 'E06347', 'entrance_id': '106347', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+16_+09', 'plan_x': '1377.280000000', 'plan_z': '2751.660000000', 'game_x': '4211.279785156', 'game_y': '0.680000007', 'game_z': '2533.659912109', 'angle_rad': '-0.178198118', 'sx': '1.318333322', 'sy': '1.015398026', 'sz': '1.120689655', 'threshold_x': '4212.296870804', 'threshold_z': '2539.306981201', 'outward_x': '0.177256514', 'outward_z': '0.984164686', 'shell_width': '21.937066473', 'shell_depth': '11.475862066', 'ground_storey_height': '4.093069441', 'upper_storey_height': '3.157887859', 'storeys': '2', 'door_width': '2.979433307', 'door_height': '2.784221386', 'door_local_x': '0.000000000', 'door_local_z': '5.737931033', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=119
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
