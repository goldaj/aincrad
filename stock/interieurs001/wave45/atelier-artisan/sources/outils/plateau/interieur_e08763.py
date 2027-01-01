"""E08763 — Maison-atelier de montage des sacoches à rabat double croisé ; invention non canonique, recette métier v45."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v45 import construire_candidat,run
ROW={'origin': 'E08763', 'entrance_id': '108763', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+05_+11', 'plan_x': '-1399.190000000', 'plan_z': '3171.880000000', 'game_x': '1434.810058594', 'game_y': '0.159999996', 'game_z': '2953.879882812', 'angle_rad': '-0.271747750', 'sx': '0.807222249', 'sy': '1.109515309', 'sz': '1.031034498', 'threshold_x': '1436.226996155', 'threshold_z': '2958.965061035', 'outward_x': '0.268415459', 'outward_z': '0.963303245', 'shell_width': '13.432178220', 'shell_depth': '10.557793256', 'ground_storey_height': '4.146258711', 'upper_storey_height': '3.450592612', 'storeys': '3', 'door_width': '1.824322282', 'door_height': '3.042290978', 'door_local_x': '0.000000000', 'door_local_z': '5.278896628', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=275
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
