"""E07257 — Maison-atelier de porte-registres à pied en trois branches ; invention non canonique, recette métier v70."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v70 import construire_candidat,run
ROW={'origin': 'E07257', 'entrance_id': '107257', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+09_+10', 'plan_x': '-432.780000000', 'plan_z': '2909.250000000', 'game_x': '2401.219970703', 'game_y': '0.479999989', 'game_z': '2691.250000000', 'angle_rad': '0.360235956', 'sx': '1.112222213', 'sy': '1.011635542', 'sz': '0.908620682', 'threshold_x': '2399.580115051', 'threshold_z': '2695.603534241', 'outward_x': '-0.352495054', 'outward_z': '0.935813676', 'shell_width': '18.507377623', 'shell_depth': '9.304275779', 'ground_storey_height': '3.780482020', 'upper_storey_height': '3.146186535', 'storeys': '3', 'door_width': '2.513622201', 'door_height': '2.773904656', 'door_local_x': '0.000000000', 'door_local_z': '4.652137890', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=233
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
