"""E09727 — Moules décoratifs à gâteaux ; invention non canonique, recette métier v5."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v5 import construire_candidat,run
ROW={'origin': 'E09727', 'entrance_id': '109727', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+19_+12', 'plan_x': '2120.100000000', 'plan_z': '3310.700000000', 'game_x': '4954.100097656', 'game_y': '-0.010000000', 'game_z': '3092.699951172', 'angle_rad': '2.717303084', 'sx': '1.144444405', 'sy': '1.076906323', 'sz': '1.138793101', 'threshold_x': '4951.699786072', 'threshold_z': '3087.386323242', 'outward_x': '-0.411673448', 'outward_z': '-0.911331428', 'shell_width': '19.043554898', 'shell_depth': '11.661241354', 'ground_storey_height': '4.123474312', 'upper_storey_height': '3.349178666', 'storeys': '2', 'door_width': '2.586444355', 'door_height': '2.952877139', 'door_local_x': '0.000000000', 'door_local_z': '5.830620677', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=335
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
