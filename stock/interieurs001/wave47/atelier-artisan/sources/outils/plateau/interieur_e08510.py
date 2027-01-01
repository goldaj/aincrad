"""E08510 — Maison-atelier de montage des étuis à bride double et bouton ; invention non canonique, recette métier v47."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v47 import construire_candidat,run
ROW={'origin': 'E08510', 'entrance_id': '108510', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+04_+11', 'plan_x': '-1757.210000000', 'plan_z': '3132.990000000', 'game_x': '1076.790039062', 'game_y': '0.209999993', 'game_z': '2914.989990234', 'angle_rad': '0.664446849', 'sx': '0.909444457', 'sy': '1.091406822', 'sz': '1.099999998', 'threshold_x': '1073.317214050', 'threshold_z': '2919.423827209', 'outward_x': '-0.616623754', 'outward_z': '0.787257992', 'shell_width': '15.133155761', 'shell_depth': '11.263999980', 'ground_storey_height': '4.078587295', 'upper_storey_height': '3.394275217', 'storeys': '3', 'door_width': '2.055344472', 'door_height': '2.992637506', 'door_local_x': '0.000000000', 'door_local_z': '5.631999990', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=302
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
