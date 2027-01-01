"""E06065 — Maison-atelier de montage de petites tasses à anse haute ; invention non canonique, recette métier v34."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v34 import construire_candidat,run
ROW={'origin': 'E06065', 'entrance_id': '106065', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+07_+09', 'plan_x': '-893.460000000', 'plan_z': '2705.590000000', 'game_x': '1940.540039062', 'game_y': '0.729999959', 'game_z': '2487.590087891', 'angle_rad': '0.435285123', 'sx': '0.803888879', 'sy': '0.955709398', 'sz': '0.854310365', 'threshold_x': '1938.695630035', 'threshold_z': '2491.556274414', 'outward_x': '-0.421668954', 'outward_z': '0.906749852', 'shell_width': '13.376710953', 'shell_depth': '8.748138133', 'ground_storey_height': '3.852464583', 'upper_storey_height': '2.972256227', 'storeys': '2', 'door_width': '1.816788867', 'door_height': '2.620555169', 'door_local_x': '0.000000000', 'door_local_z': '4.374069066', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=128
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
