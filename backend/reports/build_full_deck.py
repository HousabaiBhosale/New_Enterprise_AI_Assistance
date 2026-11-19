import os
import zipfile
import shutil
import xml.etree.ElementTree as ET

def build_full_deck():
    pptx_path = r'C:\Users\HP\Downloads\frontend\ResolveX_Project_Presentation.pptx'
    block_img_path = r'C:\Users\HP\Downloads\frontend\system_block_diagram_resolvex.png'
    methodology_bold_path = r'C:\Users\HP\Downloads\frontend\proposed_methodology_resolvex_bold.png'

    files = {}
    with zipfile.ZipFile(pptx_path, 'r') as z:
        for name in z.namelist():
            files[name] = z.read(name)

    # 1. Ensure images exist in media
    with open(methodology_bold_path, 'rb') as f:
        files['ppt/media/image-4-1.png'] = f.read()
    with open(block_img_path, 'rb') as f:
        files['ppt/media/image-block-diagram.png'] = f.read()

    # 2. Update Slide 4 (Proposed Methodology):
    # Ensure it only has: Title, Large Centered Image, Slide Number
    s4_tree = ET.fromstring(files['ppt/slides/slide4.xml'])
    spTree = s4_tree.find('.//{http://schemas.openxmlformats.org/presentationml/2006/main}spTree')
    
    # Extract elements
    children = list(spTree)
    title_sp = children[2]
    pic_elem = children[3] if len(children) > 3 and children[3].tag.endswith('pic') else None
    if pic_elem is None:
        for c in children:
            if c.tag.endswith('pic'):
                pic_elem = c
                break

    # Rebuild spTree
    for c in list(spTree):
        spTree.remove(c)
    spTree.append(children[0]) # nvGrpSpPr
    spTree.append(children[1]) # grpSpPr
    spTree.append(title_sp)    # Title

    # Center the methodology picture prominently
    xfrm = pic_elem.find('.//{http://schemas.openxmlformats.org/drawingml/2006/main}xfrm')
    if xfrm is not None:
        off = xfrm.find('{http://schemas.openxmlformats.org/drawingml/2006/main}off')
        ext = xfrm.find('{http://schemas.openxmlformats.org/drawingml/2006/main}ext')
        # Center horizontally: slide width 12,192,000; pic width 6,400,000; height 5,100,000
        off.attrib['x'] = '2896000'
        off.attrib['y'] = '1450000'
        ext.attrib['cx'] = '6400000'
        ext.attrib['cy'] = '5100000'
    spTree.append(pic_elem)

    # Add slide number '4'
    slide_num_xml = '''<p:sp xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><p:nvSpPr><p:cNvPr id="99" name="SlideNum"/><p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr><p:nvPr/></p:nvSpPr><p:spPr><a:xfrm><a:off x="11064240" y="6400800"/><a:ext cx="548640" cy="274320"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr><p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:r><a:rPr lang="en-US" sz="1200"/><a:t>4</a:t></a:r></a:p></p:txBody></p:sp>'''
    spTree.append(ET.fromstring(slide_num_xml))
    files['ppt/slides/slide4.xml'] = ET.tostring(s4_tree, encoding='utf-8')

    # 3. Create Slide 10 (Methodology: Step-by-Step Execution Pipeline):
    # This will be placed as Slide 5 in presentation order!
    s10_xml = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
  <p:cSld>
    <p:spTree>
      <p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>
      <p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>
      
      <!-- Slide Title -->
      <p:sp>
        <p:nvSpPr><p:cNvPr id="2" name="Title 1"/><p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr><p:nvPr><p:ph type="title"/></p:nvPr></p:nvSpPr>
        <p:spPr><a:xfrm><a:off x="548640" y="550000"/><a:ext cx="11094720" cy="731520"/></a:xfrm></p:spPr>
        <p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:r><a:rPr lang="en-US" sz="2800" b="1"><a:solidFill><a:srgbClr val="0F172A"/></a:solidFill></a:rPr><a:t>Methodology: Step-by-Step Execution Pipeline</a:t></a:r></a:p></p:txBody>
      </p:sp>

      <!-- Step 1 Card -->
      <p:sp>
        <p:nvSpPr><p:cNvPr id="11" name="Step1"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>
        <p:spPr><a:xfrm><a:off x="548640" y="1400000"/><a:ext cx="5300000" cy="1100000"/></a:xfrm><a:prstGeom prst="roundRect"><a:avLst><a:gd name="adj" fmla="val 8000"/></a:avLst></a:prstGeom><a:solidFill><a:srgbClr val="F0F9FF"/></a:solidFill><a:ln w="25400"><a:solidFill><a:srgbClr val="0284C7"/></a:solidFill></a:ln></p:spPr>
        <p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:r><a:rPr lang="en-US" sz="1400" b="1"><a:solidFill><a:srgbClr val="0369A1"/></a:solidFill></a:rPr><a:t>1. Client Request &amp; JWT Identity Authentication</a:t></a:r></p:txBody>
      </p:sp>
      <!-- Step 1 Text -->
      <p:sp>
        <p:nvSpPr><p:cNvPr id="12" name="Step1Txt"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>
        <p:spPr><a:xfrm><a:off x="700000" y="1750000"/><a:ext cx="5000000" cy="700000"/></a:xfrm></p:spPr>
        <p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:r><a:rPr lang="en-US" sz="1100"><a:solidFill><a:srgbClr val="0F172A"/></a:solidFill></a:rPr><a:t>User submits request from React 19 SPA. FastAPI validates bearer token, verifying identity and extracting departmental role (ADMIN, HR, SALES, SUPPORT, EMPLOYEE).</a:t></a:r></p:txBody>
      </p:sp>

      <!-- Step 2 Card -->
      <p:sp>
        <p:nvSpPr><p:cNvPr id="21" name="Step2"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>
        <p:spPr><a:xfrm><a:off x="6343440" y="1400000"/><a:ext cx="5300000" cy="1100000"/></a:xfrm><a:prstGeom prst="roundRect"><a:avLst><a:gd name="adj" fmla="val 8000"/></a:avLst></a:prstGeom><a:solidFill><a:srgbClr val="EDE9FE"/></a:solidFill><a:ln w="25400"><a:solidFill><a:srgbClr val="6D28D9"/></a:solidFill></a:ln></p:spPr>
        <p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:r><a:rPr lang="en-US" sz="1400" b="1"><a:solidFill><a:srgbClr val="5B21B6"/></a:solidFill></a:rPr><a:t>2. Supervisor Intent Routing (LangGraph)</a:t></a:r></p:txBody>
      </p:sp>
      <!-- Step 2 Text -->
      <p:sp>
        <p:nvSpPr><p:cNvPr id="22" name="Step2Txt"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>
        <p:spPr><a:xfrm><a:off x="6500000" y="1750000"/><a:ext cx="5000000" cy="700000"/></a:xfrm></p:spPr>
        <p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:r><a:rPr lang="en-US" sz="1100"><a:solidFill><a:srgbClr val="0F172A"/></a:solidFill></a:rPr><a:t>Supervisor Agent evaluates conversational intent, checks RBAC matrix, and routes typed state to HR Agent, Sales Agent, or Support Agent over LangGraph StateGraph.</a:t></a:r></p:txBody>
      </p:sp>

      <!-- Step 3 Card -->
      <p:sp>
        <p:nvSpPr><p:cNvPr id="31" name="Step3"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>
        <p:spPr><a:xfrm><a:off x="548640" y="2650000"/><a:ext cx="5300000" cy="1100000"/></a:xfrm><a:prstGeom prst="roundRect"><a:avLst><a:gd name="adj" fmla="val 8000"/></a:avLst></a:prstGeom><a:solidFill><a:srgbClr val="F5F3FF"/></a:solidFill><a:ln w="25400"><a:solidFill><a:srgbClr val="7E22CE"/></a:solidFill></a:ln></p:spPr>
        <p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:r><a:rPr lang="en-US" sz="1400" b="1"><a:solidFill><a:srgbClr val="581C87"/></a:solidFill></a:rPr><a:t>3. Hybrid Context Retrieval (Qdrant RAG &amp; Live SQL)</a:t></a:r></p:txBody>
      </p:sp>
      <!-- Step 3 Text -->
      <p:sp>
        <p:nvSpPr><p:cNvPr id="32" name="Step3Txt"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>
        <p:spPr><a:xfrm><a:off x="700000" y="3000000"/><a:ext cx="5000000" cy="700000"/></a:xfrm></p:spPr>
        <p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:r><a:rPr lang="en-US" sz="1100"><a:solidFill><a:srgbClr val="0F172A"/></a:solidFill></a:rPr><a:t>Sub-agent performs semantic search via FastEmbed (384-dim) in Qdrant for company policies/SOPs while reading live relational state via SQLAlchemy ORM.</a:t></a:r></p:txBody>
      </p:sp>

      <!-- Step 4 Card -->
      <p:sp>
        <p:nvSpPr><p:cNvPr id="41" name="Step4"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>
        <p:spPr><a:xfrm><a:off x="6343440" y="2650000"/><a:ext cx="5300000" cy="1100000"/></a:xfrm><a:prstGeom prst="roundRect"><a:avLst><a:gd name="adj" fmla="val 8000"/></a:avLst></a:prstGeom><a:solidFill><a:srgbClr val="FEF08A"/></a:solidFill><a:ln w="25400"><a:solidFill><a:srgbClr val="CA8A04"/></a:solidFill></a:ln></p:spPr>
        <p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:r><a:rPr lang="en-US" sz="1400" b="1"><a:solidFill><a:srgbClr val="854D0E"/></a:solidFill></a:rPr><a:t>4. Groq LLM ReAct Reasoning &amp; Tool Selection</a:t></a:r></p:txBody>
      </p:sp>
      <!-- Step 4 Text -->
      <p:sp>
        <p:nvSpPr><p:cNvPr id="42" name="Step4Txt"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>
        <p:spPr><a:xfrm><a:off x="6500000" y="3000000"/><a:ext cx="5000000" cy="700000"/></a:xfrm></p:spPr>
        <p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:r><a:rPr lang="en-US" sz="1100"><a:solidFill><a:srgbClr val="0F172A"/></a:solidFill></a:rPr><a:t>Groq LLM (Qwen-2.5-32B / Llama-3-70B) executes Thought-Action-Observation loops, invoking exact deterministic tools (apply_leave, create_sales_order, get_revenue).</a:t></a:r></p:txBody>
      </p:sp>

      <!-- Step 5 Card -->
      <p:sp>
        <p:nvSpPr><p:cNvPr id="51" name="Step5"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>
        <p:spPr><a:xfrm><a:off x="548640" y="3900000"/><a:ext cx="5300000" cy="1100000"/></a:xfrm><a:prstGeom prst="roundRect"><a:avLst><a:gd name="adj" fmla="val 8000"/></a:avLst></a:prstGeom><a:solidFill><a:srgbClr val="FFE4E6"/></a:solidFill><a:ln w="25400"><a:solidFill><a:srgbClr val="E11D48"/></a:solidFill></a:ln></p:spPr>
        <p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:r><a:rPr lang="en-US" sz="1400" b="1"><a:solidFill><a:srgbClr val="9F1239"/></a:solidFill></a:rPr><a:t>5. Safety Threshold Validation (HITL Interceptor)</a:t></a:r></p:txBody>
      </p:sp>
      <!-- Step 5 Text -->
      <p:sp>
        <p:nvSpPr><p:cNvPr id="52" name="Step5Txt"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>
        <p:spPr><a:xfrm><a:off x="700000" y="4250000"/><a:ext cx="5000000" cy="700000"/></a:xfrm></p:spPr>
        <p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:r><a:rPr lang="en-US" sz="1100"><a:solidFill><a:srgbClr val="0F172A"/></a:solidFill></a:rPr><a:t>Automated rule engine checks safety constraints: Leave &gt; 3 days or Orders &gt; $1,000 trigger Human-in-the-Loop review; low-risk tasks proceed to auto-authorization.</a:t></a:r></p:txBody>
      </p:sp>

      <!-- Step 6 Card -->
      <p:sp>
        <p:nvSpPr><p:cNvPr id="61" name="Step6"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>
        <p:spPr><a:xfrm><a:off x="6343440" y="3900000"/><a:ext cx="5300000" cy="1100000"/></a:xfrm><a:prstGeom prst="roundRect"><a:avLst><a:gd name="adj" fmla="val 8000"/></a:avLst></a:prstGeom><a:solidFill><a:srgbClr val="FFEDD5"/></a:solidFill><a:ln w="25400"><a:solidFill><a:srgbClr val="EA580C"/></a:solidFill></a:ln></p:spPr>
        <p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:r><a:rPr lang="en-US" sz="1400" b="1"><a:solidFill><a:srgbClr val="9A3412"/></a:solidFill></a:rPr><a:t>6. Approvals Hub Review (Manager Decision)</a:t></a:r></p:txBody>
      </p:sp>
      <!-- Step 6 Text -->
      <p:sp>
        <p:nvSpPr><p:cNvPr id="62" name="Step6Txt"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>
        <p:spPr><a:xfrm><a:off x="6500000" y="4250000"/><a:ext cx="5000000" cy="700000"/></a:xfrm></p:spPr>
        <p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:r><a:rPr lang="en-US" sz="1100"><a:solidFill><a:srgbClr val="0F172A"/></a:solidFill></a:rPr><a:t>Pending proposals enter manager workspace. On [Approve], the transaction commits to PostgreSQL/SQLite; on [Reject], the operation is safely rolled back.</a:t></a:r></p:txBody>
      </p:sp>

      <!-- Step 7 Card -->
      <p:sp>
        <p:nvSpPr><p:cNvPr id="71" name="Step7"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>
        <p:spPr><a:xfrm><a:off x="548640" y="5150000"/><a:ext cx="5300000" cy="1100000"/></a:xfrm><a:prstGeom prst="roundRect"><a:avLst><a:gd name="adj" fmla="val 8000"/></a:avLst></a:prstGeom><a:solidFill><a:srgbClr val="E0F2FE"/></a:solidFill><a:ln w="25400"><a:solidFill><a:srgbClr val="0369A1"/></a:solidFill></a:ln></p:spPr>
        <p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:r><a:rPr lang="en-US" sz="1400" b="1"><a:solidFill><a:srgbClr val="0369A1"/></a:solidFill></a:rPr><a:t>7. Tamper-Evident Audit Logging</a:t></a:r></p:txBody>
      </p:sp>
      <!-- Step 7 Text -->
      <p:sp>
        <p:nvSpPr><p:cNvPr id="72" name="Step7Txt"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>
        <p:spPr><a:xfrm><a:off x="700000" y="5500000"/><a:ext cx="5000000" cy="700000"/></a:xfrm></p:spPr>
        <p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:r><a:rPr lang="en-US" sz="1100"><a:solidFill><a:srgbClr val="0F172A"/></a:solidFill></a:rPr><a:t>Audit subsystem permanently logs timestamp, user ID, active agent, tool called, parameters, and status into 'audit_logs' table for governance and forensic compliance.</a:t></a:r></p:txBody>
      </p:sp>

      <!-- Step 8 Card -->
      <p:sp>
        <p:nvSpPr><p:cNvPr id="81" name="Step8"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>
        <p:spPr><a:xfrm><a:off x="6343440" y="5150000"/><a:ext cx="5300000" cy="1100000"/></a:xfrm><a:prstGeom prst="roundRect"><a:avLst><a:gd name="adj" fmla="val 8000"/></a:avLst></a:prstGeom><a:solidFill><a:srgbClr val="DCFCE7"/></a:solidFill><a:ln w="25400"><a:solidFill><a:srgbClr val="15803D"/></a:solidFill></a:ln></p:spPr>
        <p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:r><a:rPr lang="en-US" sz="1400" b="1"><a:solidFill><a:srgbClr val="064E3B"/></a:solidFill></a:rPr><a:t>8. Multi-Channel Enterprise Delivery</a:t></a:r></p:txBody>
      </p:sp>
      <!-- Step 8 Text -->
      <p:sp>
        <p:nvSpPr><p:cNvPr id="82" name="Step8Txt"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>
        <p:spPr><a:xfrm><a:off x="6500000" y="5500000"/><a:ext cx="5000000" cy="700000"/></a:xfrm></p:spPr>
        <p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:r><a:rPr lang="en-US" sz="1100"><a:solidFill><a:srgbClr val="0F172A"/></a:solidFill></a:rPr><a:t>Conversational answers stream live over WebSockets (/ws/chat) to React UI, official PDF/Excel reports are compiled via ReportLab, and dashboard records update in real time.</a:t></a:r></p:txBody>
      </p:sp>

      <!-- Slide Number 5 -->
      <p:sp>
        <p:nvSpPr><p:cNvPr id="99" name="SlideNum"/><p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr><p:nvPr/></p:nvSpPr>
        <p:spPr><a:xfrm><a:off x="11064240" y="6400800"/><a:ext cx="548640" cy="274320"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr>
        <p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:r><a:rPr lang="en-US" sz="1200"/><a:t>5</a:t></a:r></a:p></p:txBody>
      </p:sp>

    </p:spTree>
  </p:cSld>
</p:sld>'''
    files['ppt/slides/slide10.xml'] = s10_xml.encode('utf-8')
    
    # slide10 rels
    s10_rels = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout3.xml"/></Relationships>'''
    files['ppt/slides/_rels/slide10.xml.rels'] = s10_rels.encode('utf-8')

    # 4. Update Slide 5 (now Slide 6 in sequence: Proposed System / Block Diagram):
    # Convert slide5.xml into a visual diagram slide embedding image-block-diagram.png
    s5_xml = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
  <p:cSld>
    <p:spTree>
      <p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>
      <p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>
      
      <!-- Slide Title -->
      <p:sp>
        <p:nvSpPr><p:cNvPr id="2" name="Title 1"/><p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr><p:nvPr><p:ph type="title"/></p:nvPr></p:nvSpPr>
        <p:spPr><a:xfrm><a:off x="548640" y="550000"/><a:ext cx="11094720" cy="731520"/></a:xfrm></p:spPr>
        <p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:r><a:rPr lang="en-US" sz="2800" b="1"><a:solidFill><a:srgbClr val="0F172A"/></a:solidFill></a:rPr><a:t>Proposed System / Block Diagram</a:t></a:r></p:txBody>
      </p:sp>

      <!-- Block Diagram Picture -->
      <p:pic>
        <p:nvPicPr>
          <p:cNvPr id="50" name="BlockDiagram" descr="ResolveX System Architecture Block Diagram"/>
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
      </p:pic>

      <!-- Slide Number 6 -->
      <p:sp>
        <p:nvSpPr><p:cNvPr id="99" name="SlideNum"/><p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr><p:nvPr/></p:nvSpPr>
        <p:spPr><a:xfrm><a:off x="11064240" y="6400800"/><a:ext cx="548640" cy="274320"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr>
        <p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:r><a:rPr lang="en-US" sz="1200"/><a:t>6</a:t></a:r></a:p></p:txBody>
      </p:sp>

    </p:spTree>
  </p:cSld>
</p:sld>'''
    files['ppt/slides/slide5.xml'] = s5_xml.encode('utf-8')
    
    # slide5 rels pointing to image-block-diagram.png
    s5_rels = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="../media/image-block-diagram.png"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout3.xml"/>
</Relationships>'''
    files['ppt/slides/_rels/slide5.xml.rels'] = s5_rels.encode('utf-8')

    # Update slide numbers on slides 6, 7, 8, 9 to become 7, 8, 9, 10
    num_map = {'slide6.xml': '7', 'slide7.xml': '8', 'slide8.xml': '9', 'slide9.xml': '10'}
    for s_name, new_num in num_map.items():
        if f'ppt/slides/{s_name}' in files:
            tree = ET.fromstring(files[f'ppt/slides/{s_name}'])
            # Find slide num element
            for t_node in tree.iter('{http://schemas.openxmlformats.org/drawingml/2006/main}t'):
                if t_node.text in ['6', '7', '8', '9']:
                    t_node.text = new_num
            files[f'ppt/slides/{s_name}'] = ET.tostring(tree, encoding='utf-8')

    # 5. Register slide10 in [Content_Types].xml
    ct_tree = ET.fromstring(files['[Content_Types].xml'])
    # check if slide10 override exists
    has_s10 = any(elem.attrib.get('PartName') == '/ppt/slides/slide10.xml' for elem in ct_tree)
    if not has_s10:
        ET.SubElement(ct_tree, '{http://schemas.openxmlformats.org/package/2006/content-types}Override', {
            'PartName': '/ppt/slides/slide10.xml',
            'ContentType': 'application/vnd.openxmlformats-officedocument.presentationml.slide+xml'
        })
        files['[Content_Types].xml'] = ET.tostring(ct_tree, encoding='utf-8')

    # 6. Register slide10 in ppt/_rels/presentation.xml.rels
    p_rels_tree = ET.fromstring(files['ppt/_rels/presentation.xml.rels'])
    has_r11 = any(elem.attrib.get('Id') == 'rId11' for elem in p_rels_tree)
    if not has_r11:
        ET.SubElement(p_rels_tree, '{http://schemas.openxmlformats.org/package/2006/relationships}Relationship', {
            'Id': 'rId11',
            'Type': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide',
            'Target': 'slides/slide10.xml'
        })
        files['ppt/_rels/presentation.xml.rels'] = ET.tostring(p_rels_tree, encoding='utf-8')

    # 7. Update presentation.xml slide ordering:
    # Order: slide1 (rId2), slide2 (rId3), slide3 (rId4), slide4 (rId5),
    #        slide10 (rId11) -> Methodology Steps (Slide 5),
    #        slide5 (rId6)   -> Block Diagram (Slide 6),
    #        slide6 (rId7)   -> Results & Discussions (Slide 7),
    #        slide7 (rId8)   -> Comparison (Slide 8),
    #        slide8 (rId9)   -> Conclusion (Slide 9),
    #        slide9 (rId10)  -> References (Slide 10)
    pres_tree = ET.fromstring(files['ppt/presentation.xml'])
    sldIdLst = pres_tree.find('.//{http://schemas.openxmlformats.org/presentationml/2006/main}sldIdLst')
    for c in list(sldIdLst):
        sldIdLst.remove(c)

    ordered_rids = [
        ('256', 'rId2'),   # Slide 1: Introduction
        ('257', 'rId3'),   # Slide 2: Literature Survey
        ('258', 'rId4'),   # Slide 3: Objectives
        ('259', 'rId5'),   # Slide 4: Proposed Methodology (Flow Diagram)
        ('265', 'rId11'),  # Slide 5: Methodology Steps (Pipeline)
        ('260', 'rId6'),   # Slide 6: Proposed System / Block Diagram
        ('261', 'rId7'),   # Slide 7: Results & Discussions
        ('262', 'rId8'),   # Slide 8: Comparison of Results
        ('263', 'rId9'),   # Slide 9: Conclusion
        ('264', 'rId10'),  # Slide 10: References
    ]

    for sid, rid in ordered_rids:
        ET.SubElement(sldIdLst, '{http://schemas.openxmlformats.org/presentationml/2006/main}sldId', {
            'id': sid,
            '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id': rid
        })

    files['ppt/presentation.xml'] = ET.tostring(pres_tree, encoding='utf-8')

    # Save to file
    temp_zip = pptx_path + '.tmp'
    with zipfile.ZipFile(temp_zip, 'w', compression=zipfile.ZIP_DEFLATED) as zout:
        for k, v in files.items():
            zout.writestr(k, v)

    if os.path.exists(pptx_path):
        os.remove(pptx_path)
    os.rename(temp_zip, pptx_path)
    print('Built full 10-slide presentation deck successfully!')

if __name__ == '__main__':
    build_full_deck()
