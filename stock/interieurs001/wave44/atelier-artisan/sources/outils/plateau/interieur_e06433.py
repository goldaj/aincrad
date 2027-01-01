"""E06433 — Maison-atelier de peinture de petites coupelles à liseré en pointillés ; invention non canonique, recette métier v44."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v44 import construire_candidat,run
ROW={'origin': 'E06433', 'entrance_id': '106433', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+08_+09', 'plan_x': '-651.050000000', 'plan_z': '2766.950000000', 'game_x': '2182.949951172', 'game_y': '0.659999967', 'game_z': '2548.949951172', 'angle_rad': '0.369486202', 'sx': '0.816666639', 'sy': '1.047736883', 'sz': '0.835344841', 'threshold_x': '2181.405383453', 'threshold_z': '2552.938277283', 'outward_x': '-0.361136356', 'outward_z': '0.932513020', 'shell_width': '13.589332880', 'shell_depth': '8.553931167', 'ground_storey_height': '3.915392732', 'upper_storey_height': '3.258461707', 'storeys': '3', 'door_width': '1.845666605', 'door_height': '2.872894534', 'door_local_x': '0.000000000', 'door_local_z': '4.276965584', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=119
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
