# In PDFs, not all visuals are raster images (PNG/JPG). Many charts, diagrams, or icons are vector graphics drawn using PDF drawing commands. So you need to detect two types of images:
# Raster images → embedded bitmaps
# Vector graphics → shapes (lines, paths, curves, fills)
# The trick is to detect both and convert vector graphics into an image (by rendering that region).
# some parts of the pdf it is not detecting, so the solution could be, 
# convert every pdf page to image and then extract data from image...

import fitz
import os


path=r"E:\samples"
file_path=os.path.join(path,'somatosensory.pdf')#pdf_with_images

doc=fitz.open(file_path)
for p_num,page in enumerate(doc):
    raster_images=page.get_images()
    vector_drawings=page.get_drawings()
    x_objects=page.get_xobjects()
    blocks = page.get_text("blocks")
    fpath=os.path.join(path,'images')
    
    if vector_drawings:
        for drawing in vector_drawings:
            fname=os.path.join(fpath,f'page_{p_num}_vector.png')
            rect=drawing['rect']
            pix=page.get_pixmap(clip=rect,dpi=300)
            pix.save(fname)

    
    for block in blocks:
        x0, y0, x1, y1, text, *_ = block

        # if text.strip() == "":
        fname=os.path.join(fpath,f'page_{p_num}_block.png')
        rect = fitz.Rect(x0, y0, x1, y1)

        pix = page.get_pixmap(clip=rect, dpi=300)
        # print(pix)
        pix.save(fname)


    print(f'page {p_num+1}')
    print('Raster images',len(raster_images))
    print('Vector Drawings',len(vector_drawings))
    print('X objects',len(x_objects))
    print('blocks',len(blocks))