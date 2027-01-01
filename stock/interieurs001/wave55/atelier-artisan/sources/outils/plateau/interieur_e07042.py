"""E07042 — Maison-atelier de bobines à filet et deux lisières ; invention non canonique, recette métier v55."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v55 import construire_candidat,run
ROW={'origin': 'E07042', 'entrance_id': '107042', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+02_+10', 'plan_x': '-2174.430000000', 'plan_z': '2868.890000000', 'game_x': '659.570007324', 'game_y': '0.529999971', 'game_z': '2650.889892578', 'angle_rad': '-3.100402881', 'sx': '1.266111068', 'sy': '0.937154651', 'sz': '0.911206874', 'threshold_x': '659.762118893', 'threshold_z': '2646.228470459', 'outward_x': '0.041178127', 'outward_z': '-0.999151821', 'shell_width': '21.068088164', 'shell_depth': '9.330758389', 'ground_storey_height': '3.502146930', 'upper_storey_height': '2.914550964', 'storeys': '3', 'door_width': '2.861411013', 'door_height': '2.569678052', 'door_local_x': '0.000000000', 'door_local_z': '4.665379194', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=179
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
