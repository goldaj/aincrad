"""E06693 — Maison-atelier de cadres à tissage à deux bandes verticales ; invention non canonique, recette métier v60."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v60 import construire_candidat,run
ROW={'origin': 'E06693', 'entrance_id': '106693', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+02_+10', 'plan_x': '-2176.290000000', 'plan_z': '2809.480000000', 'game_x': '657.710021973', 'game_y': '0.610000014', 'game_z': '2591.479980469', 'angle_rad': '3.078411731', 'sx': '1.363888850', 'sy': '1.053086877', 'sz': '1.086206943', 'threshold_x': '657.358882637', 'threshold_z': '2585.929697266', 'outward_x': '-0.063138896', 'outward_z': '-0.998004749', 'shell_width': '22.695110467', 'shell_depth': '11.122759094', 'ground_storey_height': '3.935385659', 'upper_storey_height': '3.275100187', 'storeys': '3', 'door_width': '3.082388801', 'door_height': '2.887564216', 'door_local_x': '0.000000000', 'door_local_z': '5.561379547', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=110
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
