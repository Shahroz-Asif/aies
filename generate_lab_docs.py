#!/usr/bin/env python3
"""Generate DOCX and PDF reports per lab.

For each lab folder (lab1, lab2, ...), create `LAB XX.docx` containing a table
with 3 rows and N columns (N = number of exercises). Row 1: Exercise labels.
Row 2: Code (monospaced). Row 3: Corresponding image (exercise*.png).

If `soffice` (LibreOffice) is available, convert the DOCX to PDF.
"""
import os
import re
import subprocess
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from pygments import highlight
from pygments.lexers import get_lexer_by_name, guess_lexer
from pygments.formatters import RtfFormatter
import io


def find_lab_dirs(root):
    dirs = []
    for name in sorted(os.listdir(root)):
        if re.match(r'^lab\d+$', name) and os.path.isdir(os.path.join(root, name)):
            dirs.append(name)
    return dirs


def find_exercises(labdir):
    # look for files starting with exercise and extension .py or .l
    entries = []
    for fname in sorted(os.listdir(labdir)):
        m = re.match(r'^(exercise\d+)(?:_.*)?\.(py|l)$', fname)
        if m:
            base = m.group(1)
            entries.append((base, fname))
    # dedupe by base and keep order
    seen = set()
    res = []
    for base, fname in entries:
        if base in seen:
            continue
        seen.add(base)
        res.append((base, fname))
    return res


def find_image_for_exercise(labdir, base):
    """Find all PNG images matching exercise base (e.g., exercise1 -> exercise1*.png)
    Also includes special additional images for specific exercises.
    Excludes input.jpg from being included."""
    images = []
    
    # Mapping of special exercises that generate additional images
    special_images = {
        ('lab2', 'exercise3'): ['weight_visualization.png'],
        ('lab5', 'exercise3'): ['training_plot.png'],
        ('lab6', 'exercise1'): ['canny_edges.png', 'sobel_edges.png', 'prewitt_edges.png'],
        ('lab6', 'exercise2'): ['canny_30_100.png', 'canny_50_150.png', 
                                 'canny_70_200.png', 'canny_100_250.png'],
        ('lab6', 'exercise3'): ['noisy_gaussian.png', 'edges_gaussian.png', 
                                 'noisy_salt_pepper.png', 'edges_salt_pepper.png'],
        ('lab7', 'exercise1'): ['contour_output.png'],
        ('lab7', 'exercise2'): ['color_filter_output.png', 'red_mask.png'],
        ('lab7', 'exercise3'): ['feature_counting_output.png'],
        ('lab9', 'exercise1'): ['face_eyes_smile_output.png'],
        ('lab9', 'exercise2'): ['face_count_output.png'],
        ('lab9', 'exercise3'): ['save_faces_output.png'],
        ('lab14', 'exercise1'): ['optimized_inference_output.png'],
        ('lab14', 'exercise2'): ['audio_feedback_output.png'],
    }
    
    # Find images matching exercise base pattern
    for fname in sorted(os.listdir(labdir)):
        # Exclude input.jpg
        if fname == 'input.jpg':
            continue
        if fname.startswith(base) and fname.endswith('.png'):
            images.append(os.path.join(labdir, fname))
    
    # Add special additional images if this exercise has them
    lab_name = os.path.basename(labdir)
    key = (lab_name, base)
    if key in special_images:
        for special_img in special_images[key]:
            special_path = os.path.join(labdir, special_img)
            if os.path.exists(special_path):
                images.append(special_path)
    
    return images


def add_syntax_highlighted_code(cell, code_text, extension):
    """Add syntax highlighted code to a cell using Pygments."""
    # Determine lexer based on extension
    if extension == 'py':
        lexer = get_lexer_by_name('python')
    elif extension == 'l':
        lexer = get_lexer_by_name('c')  # Flex uses C-like syntax
    else:
        try:
            lexer = guess_lexer(code_text)
        except:
            lexer = get_lexer_by_name('text')
    
    # Split code into lines and add with basic syntax coloring
    from pygments import lex
    from pygments.token import Token
    
    # Color mappings for common token types
    color_map = {
        Token.Keyword: RGBColor(0, 0, 255),
        Token.String: RGBColor(163, 21, 21),
        Token.Comment: RGBColor(0, 128, 0),
        Token.Name.Function: RGBColor(0, 0, 0),
        Token.Name.Class: RGBColor(43, 145, 175),
        Token.Number: RGBColor(9, 134, 88),
        Token.Operator: RGBColor(0, 0, 0),
    }
    
    p = cell.paragraphs[0]
    for token_type, token_value in lex(code_text, lexer):
        run = p.add_run(token_value)
        run.font.name = 'Courier New'
        run.font.size = Pt(8)
        
        # Apply color based on token type
        color = None
        for ttype, rgb in color_map.items():
            if token_type in ttype:
                color = rgb
                break
        if color:
            run.font.color.rgb = color


def set_cell_border(cell, **kwargs):
    """Set cell borders."""
    tc = cell._element
    tcPr = tc.get_or_add_tcPr()
    
    for edge in ('top', 'left', 'bottom', 'right'):
        if edge in kwargs:
            edge_data = kwargs[edge]
            edge_el = OxmlElement(f'w:{edge}')
            for key, value in edge_data.items():
                edge_el.set(qn(f'w:{key}'), str(value))
            tcPr.append(edge_el)


def create_doc_for_lab(root, lab):
    labpath = os.path.join(root, lab)
    exercises = find_exercises(labpath)
    if not exercises:
        return None

    doc = Document()
    
    # Add centered title
    title = doc.add_heading(lab.upper(), level=1)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # Create a separate table for each exercise (stacked vertically)
    for base, fname in exercises:
        # Each table has 3 rows, 1 column
        table = doc.add_table(rows=3, cols=1)
        table.autofit = False
        table.allow_autofit = False
        
        # Set table to use 100% width
        tbl = table._element
        tblPr = tbl.tblPr
        if tblPr is None:
            tblPr = OxmlElement('w:tblPr')
            tbl.insert(0, tblPr)
        
        tblW = OxmlElement('w:tblW')
        tblW.set(qn('w:w'), '5000')
        tblW.set(qn('w:type'), 'pct')
        tblPr.append(tblW)
        
        # Set column width to 100%
        for col in table.columns:
            col.width = Inches(6.5)
        
        # Row 1: Exercise label (centered, bold)
        cell = table.rows[0].cells[0]
        cell.text = base.replace('exercise', 'EXERCISE ').upper()
        cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
        for run in cell.paragraphs[0].runs:
            run.font.bold = True
            run.font.size = Pt(12)
        
        # Row 2: Code with syntax highlighting
        codefile = os.path.join(labpath, fname)
        code_text = ''
        extension = fname.split('.')[-1]
        try:
            with open(codefile, 'r', encoding='utf-8') as f:
                code_text = f.read()
            # Replace absolute paths with relative paths
            code_text = code_text.replace(root + '/', '')
            code_text = code_text.replace(root, '')
        except Exception:
            code_text = 'Unable to read source.'
        
        cell2 = table.rows[1].cells[0]
        add_syntax_highlighted_code(cell2, code_text, extension)
        
        # Add light gray background to code cell
        shading_elm = OxmlElement('w:shd')
        shading_elm.set(qn('w:fill'), 'F5F5F5')
        cell2._element.get_or_add_tcPr().append(shading_elm)
        
        # Row 3: Image (centered)
        cell3 = table.rows[2].cells[0]
        pngpaths = find_image_for_exercise(labpath, base)
        if pngpaths:
            # Add line break before images
            paragraph = cell3.paragraphs[0]
            paragraph.add_run('\n')
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            
            # Add all images vertically
            for idx, pngpath in enumerate(pngpaths):
                if idx > 0:
                    # Add line break between images
                    paragraph.add_run('\n')
                run = paragraph.add_run()
                try:
                    # Add image with max width of 6 inches
                    run.add_picture(pngpath, width=Inches(6))
                except Exception as e:
                    paragraph.add_run(f'[Could not add image: {e}]')
        else:
            cell3.text = '[No image available]'
            cell3.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        # Add spacing after table
        doc.add_paragraph()

    # Save to docs folder
    docs_dir = os.path.join(root, 'docs')
    os.makedirs(docs_dir, exist_ok=True)
    out_docx = os.path.join(docs_dir, f"{lab}.docx")
    doc.save(out_docx)
    return out_docx


def convert_docx_to_pdf(docx_path, root):
    # Use LibreOffice `soffice` if available
    soffice = shutil.which('soffice')
    if not soffice:
        return False, 'soffice not found'
    
    # Save PDFs to pdfs folder
    pdfs_dir = os.path.join(root, 'pdfs')
    os.makedirs(pdfs_dir, exist_ok=True)
    
    cmd = [soffice, '--headless', '--convert-to', 'pdf', docx_path, '--outdir', pdfs_dir]
    try:
        subprocess.check_call(cmd)
        return True, ''
    except subprocess.CalledProcessError as e:
        return False, str(e)


import shutil
import sys


def main():
    root = os.getcwd()
    labs = find_lab_dirs(root)
    if not labs:
        print('No lab directories found.')
        return 1

    created = []
    for lab in labs:
        print(f'Processing {lab}...')
        docx = create_doc_for_lab(root, lab)
        if docx:
            created.append(docx)
            print(f'  Created {docx}')
            # attempt PDF conversion
            soffice = shutil.which('soffice')
            if soffice:
                ok, msg = convert_docx_to_pdf(docx, root)
                if ok:
                    print(f'  Converted to PDF')
                else:
                    print(f'  PDF conversion failed: {msg}')
            else:
                print('  LibreOffice not found; skipping PDF conversion')
        else:
            print(f'  No exercises found in {lab}; skipping')

    print('\nDone.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
