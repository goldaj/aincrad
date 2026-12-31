"""E09323 — Atelier des sculpteurs de petits escargots ; invention non canonique, recette métier v16."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v16 import construire_candidat,run
ROW={'origin': 'E09323', 'entrance_id': '109323', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+03_+11', 'plan_x': '-1983.530000000', 'plan_z': '3253.890000000', 'game_x': '850.469970703', 'game_y': '0.056439999', 'game_z': '3035.889892578', 'angle_rad': '2.672099074', 'sx': '1.436111133', 'sy': '1.037703633', 'sz': '0.908620714', 'threshold_x': '848.365182037', 'threshold_z': '3031.741127319', 'outward_x': '-0.452434719', 'outward_z': '-0.891797525', 'shell_width': '23.896889248', 'shell_depth': '9.304276114', 'ground_storey_height': '3.973367212', 'upper_storey_height': '3.227258300', 'storeys': '2', 'door_width': '3.245611160', 'door_height': '2.845383363', 'door_local_x': '0.000000000', 'door_local_z': '4.652138057', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=275
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
