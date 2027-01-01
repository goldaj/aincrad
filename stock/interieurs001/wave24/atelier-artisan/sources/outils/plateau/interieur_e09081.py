"""E09081 — Maison-atelier de sculpture de petites chèvres en bois ; invention non canonique, recette métier v24."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v24 import construire_candidat,run
ROW={'origin': 'E09081', 'entrance_id': '109081', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+20_+11', 'plan_x': '2298.360000000', 'plan_z': '3219.290000000', 'game_x': '5132.359863281', 'game_y': '0.099999994', 'game_z': '3001.290039062', 'angle_rad': '2.672797210', 'sx': '0.855555556', 'sy': '1.033310890', 'sz': '1.168965517', 'threshold_x': '5129.655721741', 'threshold_z': '2995.950649414', 'outward_x': '-0.451812013', 'outward_z': '-0.892113168', 'shell_width': '14.236444446', 'shell_depth': '11.970206897', 'ground_storey_height': '4.165276198', 'upper_storey_height': '3.213596869', 'storeys': '2', 'door_width': '1.933555556', 'door_height': '2.833338461', 'door_local_x': '0.000000000', 'door_local_z': '5.985103448', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=324
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
