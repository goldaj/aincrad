"""E09595 — Maison-atelier de petits porte-linges à deux supports latéraux ; invention non canonique, recette métier v58."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v58 import construire_candidat,run
ROW={'origin': 'E09595', 'entrance_id': '109595', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+01_+12', 'plan_x': '-2458.170000000', 'plan_z': '3292.170000000', 'game_x': '375.829986572', 'game_y': '0.010000000', 'game_z': '3074.169921875', 'angle_rad': '-2.800031717', 'sx': '1.443888892', 'sy': '1.100639343', 'sz': '1.002586219', 'threshold_x': '377.549408264', 'threshold_z': '3069.333212585', 'outward_x': '0.334958265', 'outward_z': '-0.942232965', 'shell_width': '24.026311171', 'shell_depth': '10.266482885', 'ground_storey_height': '4.113089226', 'upper_storey_height': '3.422988358', 'storeys': '3', 'door_width': '3.263188897', 'door_height': '3.017953079', 'door_local_x': '0.000000000', 'door_local_z': '5.133241442', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=386
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
