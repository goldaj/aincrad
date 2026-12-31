"""E07063 — Passoires et petits filtres de cuisine ; invention non canonique, recette métier v4."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v4 import construire_candidat,run
ROW={'origin': 'E07063', 'entrance_id': '107063', 'model': 'Rue6', 'bank': 'ville', 'role_hint': 'Cuivre', 'roof': 'ardoise', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+07_+10', 'plan_x': '-954.400000000', 'plan_z': '2872.930000000', 'game_x': '1879.599975586', 'game_y': '0.529999971', 'game_z': '2654.929931641', 'angle_rad': '2.730916681', 'sx': '1.000555575', 'sy': '0.963152409', 'sz': '1.241379353', 'threshold_x': '1877.062529907', 'threshold_z': '2649.102551880', 'outward_x': '-0.399229186', 'outward_z': '-0.916851164', 'shell_width': '16.649244775', 'shell_depth': '12.711724580', 'ground_storey_height': '3.605079465', 'upper_storey_height': '2.995403991', 'storeys': '3', 'door_width': '2.158198376', 'door_height': '2.570653779', 'door_local_x': '0.000000000', 'door_local_z': '6.355862290', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=244
ROLE_INDEX=37
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
