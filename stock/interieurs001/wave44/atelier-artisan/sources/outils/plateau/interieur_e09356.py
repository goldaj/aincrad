"""E09356 — Maison-atelier de montage des petits porte-linges en aisselle ; invention non canonique, recette métier v44."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v44 import construire_candidat,run
ROW={'origin': 'E09356', 'entrance_id': '109356', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+19_+11', 'plan_x': '2109.320000000', 'plan_z': '3259.590000000', 'game_x': '4943.319824219', 'game_y': '0.049999997', 'game_z': '3041.590087891', 'angle_rad': '-0.489564854', 'sx': '0.878333331', 'sy': '0.985415757', 'sz': '0.968965538', 'threshold_x': '4945.652742920', 'threshold_z': '3045.968448181', 'outward_x': '0.470241900', 'outward_z': '0.882537566', 'shell_width': '14.615466631', 'shell_depth': '9.922207113', 'ground_storey_height': '3.972210915', 'upper_storey_height': '3.064643003', 'storeys': '2', 'door_width': '1.985033328', 'door_height': '2.702010005', 'door_local_x': '0.000000000', 'door_local_z': '4.961103557', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=341
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
