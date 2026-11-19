import os
import zipfile
import shutil
import xml.etree.ElementTree as ET

def update_deck():
    src_pptx = r'C:\Users\HP\Downloads\frontend\ResolveX_Project_Presentation.pptx'
    backup_pptx = r'C:\Users\HP\Downloads\frontend\ResolveX_Project_Presentation_backup.pptx'
    shutil.copy(src_pptx, backup_pptx)
    print('Backup saved to:', backup_pptx)

    bold_methodology_png = r'C:\Users\HP\Downloads\frontend\proposed_methodology_resolvex_bold.png'
    block_diagram_png = r'C:\Users\HP\Downloads\frontend\system_block_diagram_resolvex.png'

    # Read all files from zip
    files = {}
    with zipfile.ZipFile(src_pptx, 'r') as z:
        for name in z.namelist():
            files[name] = z.read(name)

    # 1. Update image-4-1.png with bold methodology
    with open(bold_methodology_png, 'rb') as f:
        files['ppt/media/image-4-1.png'] = f.read()

    # 2. Add image-block-diagram.png
    with open(block_diagram_png, 'rb') as f:
        files['ppt/media/image-block-diagram.png'] = f.read()

    # 3. Clean Slide 4:
    # Parse slide4.xml, remove shapes 3, 5-19, enlarge pic
    s4_tree = ET.fromstring(files['ppt/slides/slide4.xml'])
    spTree = s4_tree.find('.//{http://schemas.openxmlformats.org/presentationml/2006/main}spTree')
    
    # Identify elements to keep
    # Keep nvGrpSpPr (0), grpSpPr (1), Title sp (2), pic (4), slide number sp (20)
    children = list(spTree)
    title_elem = children[2]
    pic_elem = children[4]
    slide_num_elem = children[-1]

    # Clear spTree and re-add only desired elements
    for c in list(spTree):
        spTree.remove(c)
    
    spTree.append(children[0]) # nvGrpSpPr
    spTree.append(children[1]) # grpSpPr
    spTree.append(title_elem)  # Title
    
    # Update pic geometry: center it with full height
    # Total slide: cx=12192000, cy=6858000
    # Center pic horizontally: cx=6200000, cy=4950000 -> x = (12192000 - 6200000)/2 = 2996000, y = 1450000
    xfrm = pic_elem.find('.//{http://schemas.openxmlformats.org/drawingml/2006/main}xfrm')
    if xfrm is not None:
        off = xfrm.find('{http://schemas.openxmlformats.org/drawingml/2006/main}off')
        ext = xfrm.find('{http://schemas.openxmlformats.org/drawingml/2006/main}ext')
        if off is not None and ext is not None:
            off.attrib['x'] = '2996000'
            off.attrib['y'] = '1450000'
            ext.attrib['cx'] = '6200000'
            ext.attrib['cy'] = '4950000'
            
    spTree.append(pic_elem)
    spTree.append(slide_num_elem)
    
    files['ppt/slides/slide4.xml'] = ET.tostring(s4_tree, encoding='utf-8')
    print('Slide 4 updated with centered large diagram!')

    # 4. Create Slide 5 (Methodology: Step-by-Step Execution Pipeline):
    # We can design slide5.xml to show the 8 detailed steps
    # Let's inspect slideLayout3 or existing slide text to build clean XML
    # We'll save updated files back to pptx
    out_pptx = src_pptx
    temp_zip = out_pptx + '.tmp'
    with zipfile.ZipFile(temp_zip, 'w', compression=zipfile.ZIP_DEFLATED) as zout:
        for k, v in files.items():
            zout.writestr(k, v)

    if os.path.exists(out_pptx):
        os.remove(out_pptx)
    os.rename(temp_zip, out_pptx)
    print('PPTX updated successfully!')

if __name__ == '__main__':
    update_deck()
