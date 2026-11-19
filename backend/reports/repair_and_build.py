import os
import zipfile
import shutil
import xml.etree.ElementTree as ET

def repair_and_build():
    pptx_path = r'C:\Users\HP\Downloads\frontend\ResolveX_Project_Presentation.pptx'
    backup_pptx = r'C:\Users\HP\Downloads\frontend\ResolveX_Project_Presentation_backup.pptx'
    
    # Restore from backup first to start clean
    shutil.copy(backup_pptx, pptx_path)
    print('Restored from backup.')

    bold_methodology_png = r'C:\Users\HP\Downloads\frontend\proposed_methodology_resolvex_bold.png'
    block_diagram_png = r'C:\Users\HP\Downloads\frontend\system_block_diagram_resolvex.png'

    files = {}
    with zipfile.ZipFile(pptx_path, 'r') as z:
        for name in z.namelist():
            files[name] = z.read(name)

    # 1. Update media files
    with open(bold_methodology_png, 'rb') as f:
        files['ppt/media/image-4-1.png'] = f.read()
    with open(block_diagram_png, 'rb') as f:
        files['ppt/media/image-block-diagram.png'] = f.read()

    # 2. Update Slide 4: Clean up shapes and center the large methodology diagram
    s4_tree = ET.fromstring(files['ppt/slides/slide4.xml'])
    spTree_s4 = s4_tree.find('.//{http://schemas.openxmlformats.org/presentationml/2006/main}spTree')
    
    children_s4 = list(spTree_s4)
    # nvGrpSpPr (0), grpSpPr (1), title (2)
    nvGrp = children_s4[0]
    grpSp = children_s4[1]
    title_sp = children_s4[2]
    
    # Find the pic element
    pic_elem = None
    for c in children_s4:
        if c.tag.endswith('pic'):
            pic_elem = c
            break

    # Rebuild spTree
    for c in list(spTree_s4):
        spTree_s4.remove(c)
    spTree_s4.append(nvGrp)
    spTree_s4.append(grpSp)
    spTree_s4.append(title_sp)

    # Center the methodology picture
    xfrm = pic_elem.find('.//{http://schemas.openxmlformats.org/drawingml/2006/main}xfrm')
    if xfrm is not None:
        off = xfrm.find('{http://schemas.openxmlformats.org/drawingml/2006/main}off')
        ext = xfrm.find('{http://schemas.openxmlformats.org/drawingml/2006/main}ext')
        # Center horizontally: slide width 12,192,000; pic width 6,400,000; height 5,100,000
        off.attrib['x'] = '2896000'
        off.attrib['y'] = '1450000'
        ext.attrib['cx'] = '6400000'
        ext.attrib['cy'] = '5100000'
    spTree_s4.append(pic_elem)

    # Add slide number '4'
    slide_num_s4 = '''<p:sp xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><p:nvSpPr><p:cNvPr id="99" name="SlideNum"/><p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr><p:nvPr/></p:nvSpPr><p:spPr><a:xfrm><a:off x="11064240" y="6400800"/><a:ext cx="548640" cy="274320"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr><p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:r><a:rPr lang="en-US" sz="1200"/><a:t>4</a:t></a:r></a:p></p:txBody></p:sp>'''
    spTree_s4.append(ET.fromstring(slide_num_s4))
    files['ppt/slides/slide4.xml'] = ET.tostring(s4_tree, encoding='utf-8')

    # 3. Slide 5 (Proposed System / Block Diagram):
    # Update slide5 to embed image-block-diagram.png
    s5_tree = ET.fromstring(files['ppt/slides/slide5.xml'])
    spTree_s5 = s5_tree.find('.//{http://schemas.openxmlformats.org/presentationml/2006/main}spTree')
    children_s5 = list(spTree_s5)
    
    # Keep nvGrpSpPr (0), grpSpPr (1), title (2)
    nvGrp5 = children_s5[0]
    grpSp5 = children_s5[1]
    title5 = children_s5[2]
    
    for c in list(spTree_s5):
        spTree_s5.remove(c)
    spTree_s5.append(nvGrp5)
    spTree_s5.append(grpSp5)
    spTree_s5.append(title5)

    # Add the block diagram pic
    block_pic_xml = '''<p:pic xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">
  <p:nvPicPr>
    <p:cNvPr id="60" name="BlockDiagramPic" descr="ResolveX System Architecture Block Diagram"/>
    <p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr>
    <p:nvPr/>
  </p:nvPicPr>
  <p:blipFill>
    <a:blip r:embed="rId1"/>
    <a:stretch><a:fillRect/></a:stretch>
  </p:blipFill>
  <p:spPr>
    <a:xfrm>
      <a:off x="848640" y="1400000"/>
      <a:ext cx="10494720" cy="4950000"/>
    </a:xfrm>
    <a:prstGeom prst="rect"><a:avLst/></a:prstGeom>
  </p:spPr>
</p:pic>'''
    spTree_s5.append(ET.fromstring(block_pic_xml))

    # Add slide number '5'
    slide_num_s5 = '''<p:sp xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><p:nvSpPr><p:cNvPr id="99" name="SlideNum"/><p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr><p:nvPr/></p:nvSpPr><p:spPr><a:xfrm><a:off x="11064240" y="6400800"/><a:ext cx="548640" cy="274320"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr><p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:r><a:rPr lang="en-US" sz="1200"/><a:t>5</a:t></a:r></a:p></p:txBody></p:sp>'''
    spTree_s5.append(ET.fromstring(slide_num_s5))
    files['ppt/slides/slide5.xml'] = ET.tostring(s5_tree, encoding='utf-8')

    # Update slide5 rels to point to image-block-diagram.png
    s5_rels_xml = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="../media/image-block-diagram.png"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout3.xml"/>
</Relationships>'''
    files['ppt/slides/_rels/slide5.xml.rels'] = s5_rels_xml.encode('utf-8')

    # Save to file
    temp_zip = pptx_path + '.tmp'
    with zipfile.ZipFile(temp_zip, 'w', compression=zipfile.ZIP_DEFLATED) as zout:
        for k, v in files.items():
            zout.writestr(k, v)

    if os.path.exists(pptx_path):
        os.remove(pptx_path)
    os.rename(temp_zip, pptx_path)
    print('PPTX updated cleanly with enlarged Slide 4 and visual Slide 5!')

if __name__ == '__main__':
    repair_and_build()
