"""E06816 — Maison-atelier de plats à pied large et bande intérieure ; invention non canonique, recette métier v61."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v61 import construire_candidat,run
ROW={'origin': 'E06816', 'entrance_id': '106816', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+05_+10', 'plan_x': '-1332.480000000', 'plan_z': '2829.080000000', 'game_x': '1501.520019531', 'game_y': '0.579999983', 'game_z': '2611.080078125', 'angle_rad': '0.352207441', 'sx': '0.790555529', 'sy': '1.070692301', 'sz': '0.977586199', 'threshold_x': '1499.793358459', 'threshold_z': '2615.778065186', 'outward_x': '-0.344970580', 'outward_z': '0.938613498', 'shell_width': '13.154844006', 'shell_depth': '10.010482681', 'ground_storey_height': '4.001177128', 'upper_storey_height': '3.329853055', 'storeys': '3', 'door_width': '1.786655496', 'door_height': '2.935838289', 'door_local_x': '0.000000000', 'door_local_z': '5.005241341', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=114
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
