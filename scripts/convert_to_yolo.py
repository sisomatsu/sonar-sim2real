import os
import xml.etree.ElementTree as ET

classes = ['cube', 'ball', 'cylinder', 'human body', 'tyre', 
           'circle cage', 'square cage', 'metal bucket', 'plane', 'rov']

def convert(size, box):
    dw = 1.0 / size[0]
    dh = 1.0 / size[1]
    x = (box[0] + box[1]) / 2.0
    y = (box[2] + box[3]) / 2.0
    w = box[1] - box[0]
    h = box[3] - box[2]
    return (x*dw, y*dh, w*dw, h*dh)

def convert_annotation(xml_path, out_path):
    tree = ET.parse(xml_path)
    root = tree.getroot()
    size = root.find('size')
    w = int(size.find('width').text)
    h = int(size.find('height').text)
    with open(out_path, 'w') as out:
        for obj in root.iter('object'):
            cls = obj.find('name').text.lower().strip()
            if cls not in classes:
                continue
            cls_id = classes.index(cls)
            xmlbox = obj.find('bndbox')
            b = (float(xmlbox.find('xmin').text), float(xmlbox.find('xmax').text),
                 float(xmlbox.find('ymin').text), float(xmlbox.find('ymax').text))
            bb = convert((w, h), b)
            out.write(f"{cls_id} {' '.join(f'{x:.6f}' for x in bb)}\n")

for split in ['UATD_Training', 'UATD_Test_1', 'UATD_Test_2']:
    ann_dir = f'/isaac-sim/{split}/annotations'
    label_dir = f'/isaac-sim/{split}/labels'
    os.makedirs(label_dir, exist_ok=True)
    for xml_file in os.listdir(ann_dir):
        if xml_file.endswith('.xml'):
            convert_annotation(f'{ann_dir}/{xml_file}', f'{label_dir}/{xml_file.replace(".xml", ".txt")}')
    print(f'{split}: done')
