"""E06570 — Maison-atelier de montage des petits métiers à cadre oblique ; invention non canonique, recette métier v44."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v44 import construire_candidat,run
ROW={'origin': 'E06570', 'entrance_id': '106570', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+20_+10', 'plan_x': '2399.730000000', 'plan_z': '2788.520000000', 'game_x': '5233.729980469', 'game_y': '0.629999995', 'game_z': '2570.520019531', 'angle_rad': '-2.881014981', 'sx': '1.023888884', 'sy': '1.025142550', 'sz': '0.896551732', 'threshold_x': '5234.912631149', 'threshold_z': '2566.084638672', 'outward_x': '0.257638766', 'outward_z': '-0.966241309', 'shell_width': '17.037511032', 'shell_depth': '9.180689734', 'ground_storey_height': '3.925270826', 'upper_storey_height': '3.188193332', 'storeys': '2', 'door_width': '2.313988878', 'door_height': '2.810940873', 'door_local_x': '0.000000000', 'door_local_z': '4.590344867', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=181
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
