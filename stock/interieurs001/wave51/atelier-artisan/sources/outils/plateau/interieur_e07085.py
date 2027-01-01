"""E07085 — Maison-atelier de petits paniers à plantes à poignée haute ; invention non canonique, recette métier v51."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v51 import construire_candidat,run
ROW={'origin': 'E07085', 'entrance_id': '107085', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+01_+10', 'plan_x': '-2397.620000000', 'plan_z': '2877.650000000', 'game_x': '436.380004883', 'game_y': '0.519999981', 'game_z': '2659.649902344', 'angle_rad': '0.307003415', 'sx': '0.858888876', 'sy': '0.987298548', 'sz': '0.944827585', 'threshold_x': '434.918090057', 'threshold_z': '2664.261233826', 'outward_x': '-0.302203523', 'outward_z': '0.953243427', 'shell_width': '14.291910897', 'shell_depth': '9.675034469', 'ground_storey_height': '3.689534675', 'upper_storey_height': '3.070498485', 'storeys': '3', 'door_width': '1.941088860', 'door_height': '2.707172619', 'door_local_x': '0.000000000', 'door_local_z': '4.837517234', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=169
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
