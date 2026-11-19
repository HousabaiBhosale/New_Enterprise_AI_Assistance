import os
import zipfile
import shutil
import xml.etree.ElementTree as ET

def apply_simple():
    pptx_path = r'C:\Users\HP\Downloads\frontend\ResolveX_Project_Presentation.pptx'
    s_method_png = r'C:\Users\HP\Downloads\frontend\proposed_methodology_simple.png'
    s_block_png = r'C:\Users\HP\Downloads\frontend\system_block_diagram_simple.png'

    files = {}
    with zipfile.ZipFile(pptx_path, 'r') as z:
        for name in z.namelist():
            files[name] = z.read(name)

    # 1. Update media files
    with open(s_method_png, 'rb') as f:
        files['ppt/media/image-4-1.png'] = f.read()
    with open(s_block_png, 'rb') as f:
        files['ppt/media/image-block-diagram.png'] = f.read()

    # 2. Update Slide 4 pic transform for 16:9 widescreen
    s4_tree = ET.fromstring(files['ppt/slides/slide4.xml'])
    pic_s4 = s4_tree.find('.//{http://schemas.openxmlformats.org/presentationml/2006/main}pic')
    if pic_s4 is not None:
        xfrm = pic_s4.find('.//{http://schemas.openxmlformats.org/drawingml/2006/main}xfrm')
        off = xfrm.find('{http://schemas.openxmlformats.org/drawingml/2006/main}off')
        ext = xfrm.find('{http://schemas.openxmlformats.org/drawingml/2006/main}ext')
        off.attrib['x'] = '848640'
        off.attrib['y'] = '1400000'
        ext.attrib['cx'] = '10494720'
        ext.attrib['cy'] = '4950000'
    files['ppt/slides/slide4.xml'] = ET.tostring(s4_tree, encoding='utf-8')

    # 3. Update Slide 5 pic transform for 16:9 widescreen
    s5_tree = ET.fromstring(files['ppt/slides/slide5.xml'])
    pic_s5 = s5_tree.find('.//{http://schemas.openxmlformats.org/presentationml/2006/main}pic')
    if pic_s5 is not None:
        xfrm = pic_s5.find('.//{http://schemas.openxmlformats.org/drawingml/2006/main}xfrm')
        off = xfrm.find('{http://schemas.openxmlformats.org/drawingml/2006/main}off')
        ext = xfrm.find('{http://schemas.openxmlformats.org/drawingml/2006/main}ext')
        off.attrib['x'] = '848640'
        off.attrib['y'] = '1400000'
        ext.attrib['cx'] = '10494720'
        ext.attrib['cy'] = '4950000'
    files['ppt/slides/slide5.xml'] = ET.tostring(s5_tree, encoding='utf-8')

    # Save to zip
    temp_zip = pptx_path + '.tmp'
    with zipfile.ZipFile(temp_zip, 'w', compression=zipfile.ZIP_DEFLATED) as zout:
        for k, v in files.items():
            zout.writestr(k, v)

    if os.path.exists(pptx_path):
        os.remove(pptx_path)
    os.rename(temp_zip, pptx_path)
    print('Applied simple diagrams to PPTX successfully!')

    # Copy files to common public and report folders
    shutil.copy(s_method_png, r'C:\Users\HP\Downloads\frontend\proposed_methodology_diagram_corrected.png')
    shutil.copy(s_method_png, r'C:\Users\HP\Downloads\frontend\frontend\public\proposed_methodology_diagram_corrected.png')
    shutil.copy(s_block_png, r'C:\Users\HP\Downloads\frontend\frontend\public\system_block_diagram_simple.png')

if __name__ == '__main__':
    apply_simple()
