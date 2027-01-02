"""E08408 — Maison-atelier de paquets à pli central et deux caches circulaires ; invention non canonique, recette métier v77."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v77 import construire_candidat,run
ROW={'origin': 'E08408', 'entrance_id': '108408', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+07_+11', 'plan_x': '-822.490000000', 'plan_z': '3115.130000000', 'game_x': '2011.510009766', 'game_y': '0.229999989', 'game_z': '2897.129882812', 'angle_rad': '0.395840667', 'sx': '1.086111140', 'sy': '1.025440216', 'sz': '0.866379326', 'threshold_x': '2009.799612427', 'threshold_z': '2901.222731934', 'outward_x': '-0.385583986', 'outward_z': '0.922672743', 'shell_width': '18.072889364', 'shell_depth': '8.871724293', 'ground_storey_height': '3.682355816', 'upper_storey_height': '3.189119072', 'storeys': '3', 'door_width': '2.454611176', 'door_height': '2.811757072', 'door_local_x': '0.000000000', 'door_local_z': '4.435862147', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=209
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
