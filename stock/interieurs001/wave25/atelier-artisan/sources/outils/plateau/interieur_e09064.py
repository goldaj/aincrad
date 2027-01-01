"""E09064 — Maison-atelier de montage des petites trousses de couture ; invention non canonique, recette métier v25."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v25 import construire_candidat,run
ROW={'origin': 'E09064', 'entrance_id': '109064', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+06_+11', 'plan_x': '-1198.200000000', 'plan_z': '3217.320000000', 'game_x': '1635.800048828', 'game_y': '0.099999994', 'game_z': '2999.320068359', 'angle_rad': '0.464781159', 'sx': '1.152777796', 'sy': '0.988178670', 'sz': '0.902586229', 'threshold_x': '1633.728682709', 'threshold_z': '3003.451087036', 'outward_x': '-0.448227186', 'outward_z': '0.893919678', 'shell_width': '19.182222531', 'shell_depth': '9.242482980', 'ground_storey_height': '3.983348220', 'upper_storey_height': '3.073235665', 'storeys': '2', 'door_width': '2.605277820', 'door_height': '2.709585914', 'door_local_x': '0.000000000', 'door_local_z': '4.621241490', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=274
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
