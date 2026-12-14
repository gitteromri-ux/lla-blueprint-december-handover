# The Longevity Blueprint | December 2026

The revised material is the current version. Numbers 01 to 10 are films. Numbers 11 to 15 are static ads. The older version is archived separately, not approved for launch.

## Use the finished exports

Use the README for the 4K download links. Open lla-review/media for NN.mp4 and NN.jpg in 9:16, and NN-feed.mp4 and NN-feed.jpg in 4:5. JPGs for films are matching covers. The three first-person pieces are illustrative exercises, not recorded testimonials. The older set is under Rejected and the rejected release.

## Edit without an account

Use the repository root as the working directory. Download all 18 individual source clips from the assets release into hires/. The complete offline gallery is under lla-review/. Open lla-review/index.html locally in a browser to review the ads. Keep the folder structure intact. The SVG folder contains the individual vector layouts. No Perplexity account or project access is required to edit these files.

Edit the wording in Edit-scenes.csv, using UTF-8 and keeping the columns in place. The first two lines of the headline are separate fields. Change the caption opening in the first row for each ad. The clip and source time are specified per scene. Leave the special words course and offer in Supporting_copy alone: those rows use the shared course line and payment terms in cutlla.py, inside plate(). Layout 1 puts the image first, 0 puts the headline first. Edits to tuition should also be reflected in project.py and lla-review/index.html.

Install Python 3.10 or later, Pillow, NumPy and FFmpeg with libx264. Run these commands from the project folder:

    python -m pip install Pillow numpy
    python project.py
    python project.py 1 5 14
    python project.py all

The first project command updates captions and gallery data only. The second rebuilds just the selected IDs, and the third rebuilds the whole set. Output goes to Blueprint-Masters/ and lla-review/media/. Run one render at a time. Keep backups before replacing files. No API or credentials are required.

## Contents and rights

The editable design is native Python and FFmpeg, not a Photoshop or Premiere project. The SVG folder has 30 opening layouts with live text, embedded photography, background and logo in vertical and feed sizes. Install the included Cormorant Garamond Medium, Medium Italic and Lato Medium fonts to edit in a vector editor. After rebuilding the posters from the sheet, run python vector.py to regenerate both sets. This overwrites the SVGs. Changes made directly in an SVG do not change the video.

See Footage.csv for the exact source names. The footage comes from the supplied Academy library. The sound bed is extracted from the existing Particles campaign master, rawlla/9x16.mp4. The AAC copy of that soundtrack is provided for editing. It is not a separate recording or a new music license. Keep the source material with the authorized team and observe existing stock and music rights.

Course and offer reference: https://www.longevitylifeacademy.com/

Music reference: https://gitteromri-ux.github.io/lla-blueprint-banners-nov/blueprint-v21/

Confirm the offer is active before launch. No ads have been published to Meta.
    35
