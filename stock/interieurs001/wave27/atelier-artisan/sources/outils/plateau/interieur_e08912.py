"""E08912 — Maison-atelier de montage des étuis de peigne à fermeture latérale ; invention non canonique, recette métier v27."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v27 import construire_candidat,run
ROW={'origin': 'E08912', 'entrance_id': '108912', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+20_+11', 'plan_x': '2449.550000000', 'plan_z': '3194.010000000', 'game_x': '5283.549804688', 'game_y': '0.129999995', 'game_z': '2976.010009766', 'angle_rad': '-2.505071101', 'sx': '1.149444444', 'sy': '1.067092538', 'sz': '0.881034483', 'threshold_x': '5286.231089783', 'threshold_z': '2972.382490234', 'outward_x': '0.594401786', 'outward_z': '-0.804168214', 'shell_width': '19.126755543', 'shell_depth': '9.021793106', 'ground_storey_height': '4.085897328', 'upper_storey_height': '3.318657793', 'storeys': '2', 'door_width': '2.597744443', 'door_height': '2.925967739', 'door_local_x': '0.000000000', 'door_local_z': '4.510896553', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=316
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
