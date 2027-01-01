"""E08918 — Maison-atelier de sculpture de petites chouettes en bois ; invention non canonique, recette métier v28."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v28 import construire_candidat,run
ROW={'origin': 'E08918', 'entrance_id': '108918', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+07_+11', 'plan_x': '-853.920000000', 'plan_z': '3195.710000000', 'game_x': '1980.079956055', 'game_y': '0.129160002', 'game_z': '2977.709960938', 'angle_rad': '-2.793224930', 'sx': '0.927777775', 'sy': '0.957663894', 'sz': '0.895689674', 'threshold_x': '1981.645428009', 'threshold_z': '2973.399501343', 'outward_x': '0.341364035', 'outward_z': '-0.939931165', 'shell_width': '15.438222183', 'shell_depth': '9.171862266', 'ground_storey_height': '3.666895049', 'upper_storey_height': '2.978334709', 'storeys': '2', 'door_width': '2.096777773', 'door_height': '2.625914397', 'door_local_x': '0.000000000', 'door_local_z': '4.585931133', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=355
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
