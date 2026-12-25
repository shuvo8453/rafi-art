from pathlib import Path
import html
import re
import shutil
import pymupdf

ROOT = Path(r'C:\Users\New user\Desktop\Rafi\artists-main\24-Saiful Islam Shuvo')
SOURCE = Path(r'C:\Users\New user\Documents\Country\Shuvo\Saiful_Islam_Shuvo_Monsoon_Light_Gallery_Cover.pdf')
doc = pymupdf.open(SOURCE)
portfolio = 'assets/docs/' + SOURCE.name
shutil.copyfile(SOURCE, ROOT / portfolio)

def extract_image(page, stem):
    info = page.get_image_info(xrefs=True)
    assert len(info) == 1
    image = doc.extract_image(info[0]['xref'])
    path = 'assets/images/' + stem + '.' + image['ext']
    (ROOT / path).write_bytes(image['image'])
    return path, image['width'], image['height']

cover, cover_width, cover_height = extract_image(doc[0], 'monsoon-light-gallery-cover')
cards = []
for number, page in enumerate(doc[3:23], 1):
    lines = page.get_text().splitlines()
    medium_index = next(i for i, line in enumerate(lines) if line.startswith('Watercolour on paper'))
    title = lines[medium_index - 1]
    medium = ' / '.join(part.strip() for part in lines[medium_index].split('/'))
    description = ' '.join(lines[medium_index + 1:])
    path, width, height = extract_image(page, f'monsoon-light-{number:02d}')
    esc = html.escape
    cards.append(f'''            <article class="work-card landscape" data-category="Monsoon Light"
              tabindex="0" role="button" aria-haspopup="dialog" aria-label="Open {esc(title)}">
              <div class="work-image">
                <img src="{path}" alt="{esc(title)} - watercolour by Saiful Islam Shuvo"
                  loading="lazy" decoding="async" width="{width}" height="{height}" />
              </div>
              <div class="work-meta">
                <div><h3>{esc(title)}</h3><p>{esc(medium)}</p></div>
                <span>{number:02d} / 20</span>
              </div>
              <div class="work-description">{esc(description)}</div>
            </article>''')

index_path = ROOT / 'index.html'
index = index_path.read_text(encoding='utf-8')
index = index.replace('Saiful_Islam_Shuvo_Professional_Artist_Profile.pdf', SOURCE.name)
index = index.replace('<title>Saiful Islam Shuvo — Senior Visual Artist and PhD Researcher</title>', '<title>Monsoon Light — Saiful Islam Shuvo</title>')
index = index.replace('Saiful Islam Shuvo — Senior Visual Artist and PhD Researcher. Professional profile, curriculum vitae and selected works.', 'Monsoon Light: twenty watercolours of rural Bangladesh by Saiful Islam Shuvo, Senior Visual Artist and PhD Researcher. Art, sculpture and research portfolio.')
index = index.replace('content="Saiful Islam Shuvo — Senior Visual Artist and PhD Researcher"', 'content="Monsoon Light — Saiful Islam Shuvo"')
index = index.replace('Professional profile, curriculum vitae and selected digital artworks by Saiful Islam Shuvo.', 'Twenty studies of rural Bangladesh: watercolours, an artist statement and the professional record of Saiful Islam Shuvo.')
index = index.replace('Bangladesh &middot; Artist dossier 2026', 'Bangladesh &middot; Art &amp; Research Portfolio')
index = index.replace('<h1><span>Saiful</span><span>Islam Shuvo</span></h1>', '<h1><span>Saiful Islam</span><span>Shuvo</span></h1>\n            <p class="collection-title">Monsoon Light</p>')
index = index.replace('Senior Visual Artist, National Sculpture Gallery, Bangladesh', 'Twenty studies of rural Bangladesh')
index = index.replace('Explore selected works', 'Explore Monsoon Light')
index = index.replace('src="assets/images/work-01.webp"\n                alt="River of Time, digital art by Saiful Islam Shuvo"\n                width="636"\n                height="796"', f'src="{cover}"\n                alt="Saiful Islam Shuvo speaking in a gallery beside a landscape artwork"\n                width="{cover_width}"\n                height="{cover_height}"\n                fetchpriority="high"')
index = index.replace('Digital art &middot; Sculpture &middot; Research', 'Art &middot; Sculpture &middot; Research')
index = index.replace('<div class="eyebrow">Selected works</div>\n              <h2>Colour, landscape &amp; figure.</h2>', '<div class="eyebrow">Monsoon Light / 20 works</div>\n              <h2>Twenty studies of rural Bangladesh.</h2>')
index = re.sub(r'The selected digital works bring together rivers, harvest fields,\s+city skylines, and stylised figures through geometric forms and\s+layers of colour\.', 'Watercolour on paper. Each work measures 38.1 × 55.9 cm.\n              Explore the twenty works and their accompanying descriptions.', index, count=1)
index = re.sub(r'(<div class="works-grid">).*?(\n          </div>\n        </div>\n      </section>)', lambda m: m[1] + '\n' + '\n'.join(cards) + m[2], index, count=1, flags=re.S)

statement = '''      <section class="section statement" id="statement" aria-labelledby="statement-title">
        <div class="container">
          <div class="eyebrow">Statement of practice</div>
          <h2 id="statement-title">Monsoon Light</h2>
          <blockquote>I look for the small gesture that gives a landscape its scale. A man
            leans on a bamboo pole, and suddenly I can feel how far he has to
            travel across the water.</blockquote>
          <div class="statement-pillars">
            <div><h3>Colour</h3><p>I follow a single colour through a scene. A red sari catches the sun in a
              courtyard. At the pond, red breaks into short strokes on the water.</p></div>
            <div><h3>Form</h3><p>The curve of a boat and the weight of a clay pot draw me to sculpture. I look
              for the point where light describes the turn of a surface.</p></div>
            <div><h3>Distance</h3><p>A bicycle on a bridge tells me its width. A kite above a flooded field
              draws my eye from the children on the bank to the height of the clouds.</p></div>
          </div>
        </div>
      </section>
'''
index = index.replace('      <section class="section" id="work">', statement + '      <section class="section alt" id="work">')
index = index.replace('<h2>Visual art &amp; research.</h2>', '<h2>Visual artist, sculptor and researcher.</h2>')
index = re.sub(r'            <p>\s+Saiful Islam Shuvo is a Bangladeshi visual artist whose exhibition.*?</p>\s+<p>\s+His professional record includes international art workshops, art.*?</p>', '''            <p>I am a Bangladeshi visual artist and PhD researcher. My work moves between sculpture
              and images of the places people live and work, from rivers and harvest fields to city streets.</p>
            <p>I have held solo exhibitions in Dhaka and Rajshahi and shown work in group exhibitions
              across Asia. My workshop practice includes clay modelling, stone carving and metal sculpture.</p>''', index, count=1, flags=re.S)
index = index.replace('<strong>Primary fields</strong\n                ><span>Digital Art &amp; Sculpture</span>', '<strong>Studio practice</strong\n                ><span>Sculpture, installation and public art</span>')
index = index.replace('<strong>Designation</strong><span>Senior Visual Artist</span>', '<strong>Exhibition focus</strong><span>Dimensions of Imagination</span>\n                <span class="fact-detail">National Art Gallery, Dhaka, 2026</span>')
index = index.replace('View the complete structured CV online or download the 18-page\n                artist dossier with professional profile, curriculum vitae and\n                10 selected digital artworks.', 'View the professional CV online or download the 29-page\n                Monsoon Light portfolio, featuring twenty watercolours, the\n                artist statement, exhibitions and professional practice.')
index = re.sub(r'Senior Visual Artist and PhD Researcher\. Digital art and\s+sculpture\.', 'Senior Visual Artist and PhD Researcher. Art, sculpture and research.', index)
index = index.replace('Studio: Dhaka, Bangladesh', 'Bangladesh')
index = index.replace('Download dossier', 'Download portfolio').replace('Download artist dossier', 'Download art portfolio')
index = index.replace('<div class="medium">Digital art</div>', '<div class="medium"></div>')
index = index.replace('aria-label="Artwork viewer"', 'aria-labelledby="artwork-title"')
index = index.replace('<button class="lightbox-close" aria-label="Close artwork">', '<button class="lightbox-close" type="button" aria-label="Close artwork">')
index = index.replace('<h3></h3>', '<h3 id="artwork-title"></h3>')
index_path.write_text(index, encoding='utf-8')

cv_path = ROOT / 'cv.html'
cv = cv_path.read_text(encoding='utf-8')
cv = cv.replace('Saiful_Islam_Shuvo_Professional_Artist_Profile.pdf', SOURCE.name)
cv = cv.replace('Download 18-page dossier', 'Download 29-page portfolio').replace('Download dossier', 'Download portfolio').replace('Download artist dossier', 'Download art portfolio')
cv = cv.replace('Professional profile, curriculum vitae and selected digital artworks by Saiful Islam Shuvo.', 'Monsoon Light: watercolours, sculpture and the professional record of Saiful Islam Shuvo.')
cv = cv.replace('Digital art and sculpture.', 'Art, sculpture and research.')
cv = cv.replace('Studio: Dhaka, Bangladesh', 'Bangladesh')
cv = re.sub(r'<p>Saiful Islam Shuvo is a Bangladeshi visual artist whose exhibition.*?</p>', '''<p>I am a Bangladeshi visual artist and PhD researcher. My work moves between sculpture and images of the places people live and work, from rivers and harvest fields to city streets.</p><p>I have held solo exhibitions in Dhaka and Rajshahi and shown work in group exhibitions across Asia. My workshop practice includes clay modelling, stone carving and metal sculpture.</p><p><strong>Studio practice:</strong> Sculpture, installation and public art.</p><p><strong>Monsoon Light:</strong> Twenty studies of rural Bangladesh. Watercolour on paper, 38.1 × 55.9 cm each. <a href="index.html#work">Explore the collection</a>.</p>''', cv, count=1, flags=re.S)
cv_path.write_text(cv, encoding='utf-8')

readme = '''SAIFUL ISLAM SHUVO - MONSOON LIGHT

Senior Visual Artist and PhD Researcher

Upload the website directory to your hosting root, preserving its folder structure.
index.html - Monsoon Light collection, statement, biography and professional record
cv.html - full printable professional CV
assets/docs/Saiful_Islam_Shuvo_Monsoon_Light_Gallery_Cover.pdf - 29-page portfolio
assets/images/monsoon-light-* - cover photograph and 20 artworks extracted from the PDF

The biography, statement, artwork titles, medium, dimensions, descriptions and professional
record follow the supplied Monsoon Light PDF. Dates, locations and qualifications are
included only where supplied. Older digital-art assets and dossiers are retained locally
but are no longer linked by the website.

The website uses local assets and requires no external libraries or fonts.
'''
(ROOT / 'README_UPLOAD.txt').write_text(readme, encoding='utf-8')
print('Updated homepage, CV and upload notes; copied portfolio and extracted 21 images.')
