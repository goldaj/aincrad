"""E07437 — Maison-atelier de cahiers à plaque de titre ; invention non canonique, recette métier v57."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v57 import construire_candidat,run
ROW={'origin': 'E07437', 'entrance_id': '107437', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+03_+10', 'plan_x': '-1983.310000000', 'plan_z': '2937.030000000', 'game_x': '850.690002441', 'game_y': '0.449999988', 'game_z': '2719.030029297', 'angle_rad': '2.913827186', 'sx': '1.087222215', 'sy': '1.150292397', 'sz': '1.254310308', 'threshold_x': '849.239891205', 'threshold_z': '2712.773820801', 'outward_x': '-0.225801267', 'outward_z': '-0.974173387', 'shell_width': '18.091377653', 'shell_depth': '12.844137549', 'ground_storey_height': '4.130699996', 'upper_storey_height': '3.577409353', 'storeys': '3', 'door_width': '2.457122205', 'door_height': '3.154101751', 'door_local_x': '0.000000000', 'door_local_z': '6.422068775', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=197
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
