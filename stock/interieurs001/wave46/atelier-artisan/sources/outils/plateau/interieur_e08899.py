"""E08899 — Maison-atelier de sculpture des petits chats assis à oreilles dressées ; invention non canonique, recette métier v46."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v46 import construire_candidat,run
ROW={'origin': 'E08899', 'entrance_id': '108899', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+17_+11', 'plan_x': '1736.790000000', 'plan_z': '3192.490000000', 'game_x': '4570.790039062', 'game_y': '0.132039994', 'game_z': '2974.489990234', 'angle_rad': '-2.752907829', 'sx': '0.796666665', 'sy': '1.077875495', 'sz': '0.849137929', 'threshold_x': '4572.437651062', 'threshold_z': '2970.466697998', 'outward_x': '0.378971669', 'outward_z': '-0.925408274', 'shell_width': '13.256533310', 'shell_depth': '8.695172389', 'ground_storey_height': '3.870650902', 'upper_storey_height': '3.352192789', 'storeys': '3', 'door_width': '1.800466663', 'door_height': '2.955534607', 'door_local_x': '0.000000000', 'door_local_z': '4.347586195', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=325
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
