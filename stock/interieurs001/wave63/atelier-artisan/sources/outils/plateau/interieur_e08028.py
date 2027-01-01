"""E08028 — Maison-atelier de plateaux avec coupe et tranche de pain en biais ; invention non canonique, recette métier v63."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v63 import construire_candidat,run
ROW={'origin': 'E08028', 'entrance_id': '108028', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+08_+11', 'plan_x': '-620.600000000', 'plan_z': '3047.410000000', 'game_x': '2213.399902344', 'game_y': '0.310000002', 'game_z': '2829.409912109', 'angle_rad': '0.300894754', 'sx': '1.154444449', 'sy': '1.098932743', 'sz': '0.901724127', 'threshold_x': '2212.031590576', 'threshold_z': '2833.819313354', 'outward_x': '-0.296374879', 'outward_z': '0.955071689', 'shell_width': '19.209955627', 'shell_depth': '9.233655058', 'ground_storey_height': '4.106711661', 'upper_storey_height': '3.417680831', 'storeys': '3', 'door_width': '2.609044454', 'door_height': '3.013273582', 'door_local_x': '0.000000000', 'door_local_z': '4.616827529', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=294
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
