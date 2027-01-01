"""E06212 — Maison-atelier de bobines à fil rond et quatre boutons ; invention non canonique, recette métier v70."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v70 import construire_candidat,run
ROW={'origin': 'E06212', 'entrance_id': '106212', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+08_+09', 'plan_x': '-645.480000000', 'plan_z': '2729.660000000', 'game_x': '2188.520019531', 'game_y': '0.709999979', 'game_z': '2511.659912109', 'angle_rad': '-2.774200854', 'sx': '1.097222280', 'sy': '1.048660159', 'sz': '1.227586221', 'threshold_x': '2190.777568359', 'threshold_z': '2505.794101563', 'outward_x': '0.359182508', 'outward_z': '-0.933267339', 'shell_width': '18.257778740', 'shell_depth': '12.570482900', 'ground_storey_height': '3.918843015', 'upper_storey_height': '3.261333095', 'storeys': '3', 'door_width': '2.479722353', 'door_height': '2.875426156', 'door_local_x': '0.000000000', 'door_local_z': '6.285241450', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=125
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
