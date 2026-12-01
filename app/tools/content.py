"""SEO content engine for tools.

Produces an "About" explanation, Features, Benefits and a rich FAQ set for every
tool. Popular tools get hand-written depth (RICH); all others get strong,
capability-aware generated content so the entire 50+ catalogue is SEO-ready.

Kept separate from registry.py so content can grow without touching the tool
capability definitions. Resolved at request time by the /api/tools/{slug} route.
"""
from __future__ import annotations

from app.tools.registry import InputKind, ToolConfig

CATEGORY_LABELS = {
    "pdf-tools": "PDF",
    "image-tools": "image",
    "text-tools": "text",
    "developer-tools": "developer",
    "business-tools": "business",
}


# --- Hand-written content for popular / high-traffic tools -------------------
# Each entry may supply: about (str), faqs (list of (question, answer)).
RICH: dict[str, dict] = {
    "pdf-studio": {
        "about": (
            "PDF Studio is a complete, free online PDF editor that runs entirely in your browser. Open "
            "any PDF and edit it visually: add or edit text, insert and replace images, add links, apply "
            "filters, and fine tune each page without installing any software.\n\n"
            "Unlike simple converters, PDF Studio gives you page level control. You can reorder, "
            "duplicate, rotate, trim or delete pages, add a logo or watermark, and adjust colors, then "
            "export a clean, flattened PDF ready to share.\n\n"
            "Because everything happens on your device, your files are never uploaded to a server. There "
            "is no sign up, no watermark and no limit, and your document stays completely private."
        ),
        "faqs": [
            ("Is PDF Studio really free?",
             "Yes. PDF Studio is completely free to use, with no sign up, no watermark and no page limits."),
            ("Are my PDF files uploaded to a server?",
             "No. PDF Studio runs entirely in your browser, so your file never leaves your device. Nothing is uploaded or stored."),
            ("What can I edit in a PDF?",
             "You can add and edit text, insert or replace images, add links, apply filters, and reorder, duplicate, rotate or delete pages before exporting."),
            ("Does it work on mobile?",
             "It works best on a desktop or laptop where you have room to edit, but it will also open in modern mobile browsers."),
        ],
    },
    "emoji-face-cover": {
        "about": (
            "Emoji Face Cover hides faces in a photo behind emoji, so you can share a picture of "
            "friends, family or a crowd without showing who is in it. The tool can find the faces "
            "for you, or you can place each cover by hand, then pick an emoji, resize and rotate it, "
            "and download the finished photo.\n\n"
            "Face finding uses MediaPipe, a face detection model that runs inside your browser. The "
            "first time you use it, the model itself is downloaded from Google and jsDelivr; your "
            "photo is never sent anywhere. If detection is unavailable, the manual tools still work."
        ),
        "faqs": [
            ("Is my photo uploaded?",
             "No. The photo stays in your browser. Only the face detection model is downloaded, the "
             "first time you use automatic detection, and it never sees anything but your own device."),
            ("What if it misses a face?",
             "Add a cover by hand over any face the detector did not find, and remove any it placed "
             "by mistake. Always check the result before you share it."),
            ("Can someone remove the emoji afterwards?",
             "No. The emoji is drawn into the pixels of the downloaded image, so the face underneath "
             "is gone from that file."),
        ],
    },
    "face-blur": {
        "about": (
            "Face Blur Tool blurs faces in a photo to protect people's privacy before you post or "
            "share it. Mark each face with a box, choose how strong the blur is and whether it is an "
            "oval or a rectangle, and download the result. The blurred area in the download is exactly "
            "the area you see marked on screen.\n\n"
            "Automatic detection uses the browser's built-in face detector, which only some browsers "
            "provide, so on most desktop browsers you will mark faces by hand. Everything runs on "
            "your device and the photo is never uploaded."
        ),
        "faqs": [
            ("Why can't it find faces automatically?",
             "Automatic detection relies on a face detector built into the browser, and most desktop "
             "browsers do not include one yet. Marking faces by hand works everywhere."),
            ("How strong should the blur be?",
             "Strong enough that nobody could recognise the person. Raise the blur slider until the "
             "face is unreadable, and check the preview — it matches the download exactly."),
            ("Can a blur be undone?",
             "Not from the downloaded file: the blur replaces the original pixels. Keep your original "
             "photo if you might need it later."),
        ],
    },
    "object-remover": {
        "about": (
            "Object Remover takes an unwanted object out of a photo and fills the gap from what "
            "surrounds it — a stranger in the background, a bin, a wire, a blemish. Click the object "
            "to select it, or brush over it, then remove it and download the result.\n\n"
            "The fill is worked out from the pixels around the object, so it looks most natural on "
            "simple backgrounds such as sky, grass, walls and water. Everything runs in your browser; "
            "your photo is never uploaded."
        ),
        "faqs": [
            ("How do I select the object?",
             "Click the object with the smart selection tool and it is picked out for you. If it "
             "grabs too much or too little, switch to the brush or rectangle and mark it by hand."),
            ("Why does the filled area look smudged?",
             "The fill is built from the surrounding pixels, so it works best on plain backgrounds. "
             "On a busy area, remove the object in smaller pieces or use Retry."),
            ("Is my photo uploaded?",
             "No. The whole edit happens in your browser and nothing is sent to a server."),
        ],
    },
    "remove-text-from-image": {
        "about": (
            "Remove Text from Image clears captions, dates, labels and other text from a picture and "
            "fills the space from the background around it. Drag a box over the text, remove it, and "
            "repeat on anything left over.\n\n"
            "It works best where the text sits on a plain or gently changing background. Everything "
            "happens in your browser, so the image is never uploaded."
        ),
        "faqs": [
            ("How do I select the text?",
             "Drag a box that covers the whole piece of text. A click without dragging selects only a "
             "small square around the point you clicked."),
            ("Can I use this to remove a watermark?",
             "Only on images you own or have permission to edit. Removing a watermark from someone "
             "else's work can breach their copyright."),
            ("Is my image uploaded?",
             "No. It is processed in your browser and never leaves your device."),
        ],
    },
    "image-to-ppt": {
        "about": (
            "Image to PPT Converter turns a set of images into a PowerPoint presentation, one image per "
            "slide. Arrange the order, choose the slide size, add a title or caption to any slide, and "
            "download a .pptx file that opens in PowerPoint, Keynote and Google Slides.\n\n"
            "The presentation is built entirely in your browser, so your images are never uploaded."
        ),
        "faqs": [
            ("Will it open in PowerPoint?",
             "Yes. The download is a standard .pptx file that opens in Microsoft PowerPoint, Apple "
             "Keynote and Google Slides."),
            ("Can I edit the slides afterwards?",
             "Yes. Each image and caption is a normal slide object, so you can move, resize or "
             "restyle it in PowerPoint."),
            ("Are my images uploaded?",
             "No. The presentation is assembled in your browser."),
        ],
    },
    "image-to-video": {
        "about": (
            "Image to Video Maker turns your photos into a slideshow video. Set how long each photo "
            "shows and the transition between them, preview it, then record and download the video.\n\n"
            "The video is saved as WebM, which plays in Chrome, Edge, Firefox and most modern browsers "
            "and apps. If you need MP4 for a particular platform, convert the WebM afterwards. "
            "Everything runs in your browser and your photos are never uploaded."
        ),
        "faqs": [
            ("What format is the video?",
             "WebM. It plays in Chrome, Edge, Firefox and most modern apps. Some older phones and "
             "editors prefer MP4, in which case convert the file after downloading."),
            ("Why does recording take as long as the video?",
             "The browser records the slideshow in real time as it plays, so a 30-second video takes "
             "about 30 seconds to make."),
            ("Are my photos uploaded?",
             "No. The video is recorded in your browser."),
        ],
    },
    "bulk-image-compressor": {
        "about": (
            "Bulk Image Compressor shrinks many images at once. Add a batch of JPG, PNG, WebP or AVIF "
            "files, choose the output format and how hard to compress, and download them one by one or "
            "together in a single ZIP. Each image keeps its original dimensions.\n\n"
            "Compression runs in your browser, so a whole folder of photos can be made smaller without "
            "any of them being uploaded."
        ),
        "faqs": [
            ("Will my images lose quality?",
             "The balanced setting keeps them visually the same while cutting the file size. Use the "
             "compare view to check before and after side by side."),
            ("Does it change the image size in pixels?",
             "No. The width and height stay the same; only the file gets smaller."),
            ("Are my images uploaded?",
             "No. They are compressed on your device and never sent to a server."),
        ],
    },
    "contact-extractor": {
        "about": (
            "Contact Extractor pulls names, email addresses, phone numbers and websites out of whatever "
            "you give it — pasted text, a CSV or Excel sheet, a PDF, a Word or PowerPoint file, or a "
            "photo of a page. Duplicates are merged, and you can copy the results or export them as "
            "CSV, Excel or PDF.\n\n"
            "Reading PDFs, spreadsheets and images needs extra libraries, which are downloaded the first "
            "time you open one of those files, along with text-recognition data for images. Your files "
            "themselves are processed in your browser and are not uploaded."
        ),
        "faqs": [
            ("What files can it read?",
             "Plain text, CSV, HTML, Markdown, Excel, PDF, Word, PowerPoint and images. Images and "
             "scanned PDFs go through text recognition, which is slower and less exact than real text."),
            ("Are my files uploaded?",
             "No. They are read in your browser. Only the reading libraries themselves are downloaded, "
             "the first time you need them."),
            ("Can I use it to collect contacts for marketing?",
             "Only where you have a lawful basis to contact those people. Data protection laws such as "
             "GDPR, and anti-spam rules, still apply to contacts you extract."),
        ],
    },
    "gif-converter": {
        "about": (
            "Image to GIF Converter turns a set of photos into an animated GIF. Add your JPG or PNG "
            "images, drag them into order, set how long each frame shows, the size and whether the GIF "
            "loops, and download it.\n\n"
            "The GIF is built in your browser, so your photos are never uploaded. To take an existing "
            "GIF apart into its frames, use GIF to Frames."
        ),
        "faqs": [
            ("How many images can I use?",
             "As many as you like, but every frame adds to the file size, so a short sequence of well "
             "chosen images makes a smaller, smoother GIF."),
            ("Can I split a GIF into frames here?",
             "No — this tool builds GIFs. To split one into its frames, use the GIF to Frames tool."),
            ("Are my photos uploaded?",
             "No. The GIF is made in your browser."),
        ],
    },
    "gif-to-frames": {
        "about": (
            "GIF to Frames splits an animated GIF into its individual frames and gives them back as "
            "images you can download one at a time or together as a ZIP. Choose how many frames to "
            "keep if you only need the first part of a long animation.\n\n"
            "The GIF is sent to our server to be split and the result is deleted automatically after a "
            "short time. To make a GIF from photos instead, use Image to GIF Converter."
        ),
        "faqs": [
            ("Is my GIF stored?",
             "Only while it is being processed. Uploaded files and results are deleted automatically "
             "after a short time."),
            ("Why does it say the GIF has only one frame?",
             "The file is a still image saved as a GIF rather than an animation, so there is nothing "
             "to split."),
        ],
    },
    "seo-source-audit": {
        "about": (
            "SEO Source Audit checks a web page's on-page SEO straight from its HTML source. Paste the "
            "source, or open a saved .html file, and it reviews the title and meta description, "
            "headings, canonical and robots tags, Open Graph and Twitter tags, links, image alt text "
            "and structured data, then lists every finding with the code it came from.\n\n"
            "Because it reads the source you give it, it also works on pages that are not public yet, "
            "such as a staging site or a draft. The audit runs in your browser and the source is never "
            "uploaded. Reports can be exported as Excel, Word, CSV or PDF."
        ),
        "faqs": [
            ("How do I get a page's HTML source?",
             "Open the page in your browser, press Ctrl+U (Cmd+Option+U on a Mac) to view the source, "
             "select all and copy it, then paste it here."),
            ("Does it check the live page?",
             "It checks exactly the source you paste. Content that a page builds with JavaScript after "
             "loading will not appear in the source, so audit the rendered HTML if that matters."),
            ("Is my source code uploaded?",
             "No. The audit and every export are produced in your browser."),
        ],
    },
    "video-editor": {
        "about": (
            "Video Editor is a timeline editor that runs in your browser. Import one or more videos, "
            "cut them at the playhead, delete or reorder clips, and close the gaps. Add text in ready-made "
            "styles such as lower thirds and captions, emoji, images and animated GIFs, and arrows or "
            "highlight boxes, then drag each one on the timeline to set when it appears.\n\n"
            "The Cover / Hide tool paints over anything you need to keep out of the video, such as a "
            "number plate, a face or a screen, for exactly the seconds you choose. When you are done, "
            "export the full video, a 5-second preview, or an animated GIF.\n\n"
            "Your videos are never uploaded. Editing and exporting happen on your own device, so there "
            "is no watermark and no sign up."
        ),
        "faqs": [
            ("Are my videos uploaded?",
             "No. The editor opens your files in the browser and builds the export on your device. "
             "Nothing is sent to a server."),
            ("Why does exporting take as long as the video?",
             "The browser records the edited video as it plays, so a one-minute video takes about a "
             "minute to export. Keep the tab open until it finishes."),
            ("What format is the export?",
             "Whatever your browser can record. Chrome and Edge usually offer WebM, and some versions "
             "also offer MP4. The available formats are listed next to the Export button."),
            ("Which videos can I import?",
             "Anything your browser can play, usually MP4, WebM and MOV, up to 300 MB per video."),
        ],
    },
    "robots-txt-generator": {
        "about": (
            "Robots.txt Generator builds a robots.txt file for your site without you having to learn "
            "the syntax. Start from a template, such as Standard SEO, WordPress, E-commerce, Blog or "
            "Block AI Training, then tick the paths you want crawlers to stay out of, like the cart, "
            "the account area or internal search.\n\n"
            "Each AI crawler and search bot, including GPTBot, ClaudeBot, PerplexityBot, "
            "Google-Extended and Googlebot, can be set to Allow, Block or Ignore. The file is checked "
            "as you go and can be copied or downloaded as robots.txt.\n\n"
            "robots.txt only asks well-behaved crawlers to stay away. It does not protect private "
            "pages, so keep anything sensitive behind a login."
        ),
        "faqs": [
            ("Where do I put robots.txt?",
             "In the root of your domain, so it opens at https://yourdomain.com/robots.txt."),
            ("Can I block AI crawlers but stay in Google?",
             "Yes. Use the Block AI Training template or set each AI bot to Block. Googlebot is left "
             "alone, so your pages stay in search."),
            ("Does blocking a page remove it from Google?",
             "Not always. A blocked URL can still appear in results if other sites link to it. Use a "
             "noindex tag on the page to keep it out of search."),
        ],
    },
    "sitemap-url-extractor": {
        "about": (
            "Sitemap URL Extractor pulls every URL out of a sitemap. Paste the XML, or open a saved "
            "sitemap.xml, sitemap index, text or Markdown export, and it lists each <loc> address.\n\n"
            "The results show duplicates, HTTP and HTTPS URLs, URLs with parameters or tracking tags, "
            "every host found and how deep each path goes. You can search, filter and sort the list, "
            "remove duplicate rows, and download it as TXT, CSV or JSON. SEO Clean Copy also strips "
            "tracking parameters and fragments for you.\n\n"
            "The tool only reads the data you give it. It does not visit your site or the URLs it "
            "finds, and nothing is uploaded."
        ),
        "faqs": [
            ("How do I get my sitemap?",
             "Open https://yourdomain.com/sitemap.xml in your browser, view the page source, and copy "
             "it here. Many sites list the sitemap address in robots.txt."),
            ("Does it read sitemap index files?",
             "Yes. It lists the child sitemap addresses. Open each child sitemap and paste it in to "
             "get its page URLs."),
            ("Does it fetch the URLs?",
             "No. It only reads the sitemap text you paste or open, so it never contacts any site."),
        ],
    },
    "content-link-checker": {
        "about": (
            "Content Link Checker audits every link in an article before you publish it. Paste your "
            "content into the editor, or open a Word, PDF, HTML, Markdown or text file, and it lists each "
            "hyperlink with its anchor text, whether it is internal or external, dofollow, nofollow, "
            "sponsored or UGC, and whether it opens in a new tab. Plain URLs that were never linked and "
            "image sources are listed too.\n\n"
            "Format problems and links to #sections that do not exist are found straight away. Click "
            "Check broken links and each address is tested online, so you can spot pages that return "
            "404 or a server error. Links can be fixed one by one or in bulk, for example adding nofollow "
            "or noopener, and the cleaned content can be downloaded.\n\n"
            "Your content stays in your browser. Only the broken link check contacts the sites your "
            "links point to, and only when you ask for it."
        ),
        "faqs": [
            ("Why does a working page show as Reachable instead of OK?",
             "Some sites refuse automated checks. Reachable means the server answered, so the page is "
             "online, but it would not confirm the exact page. Open it to be sure."),
            ("Do I need to enter my website?",
             "No. Without it every link is shown in one list. With it, links are split into internal and "
             "external, which is what most SEO reviews need."),
            ("Is my content uploaded?",
             "No. The editor and the audit run in your browser. Reports are created on your device."),
        ],
    },
    "extract-text-from-image": {
        "about": (
            "Extract Text from Image reads the words in a photo, screenshot or scanned page and turns "
            "them into text you can edit and copy. It also works on PDFs, Word files and spreadsheets, "
            "and keeps more than plain text: bold and italic words, text colours, alignment and tables "
            "come through into an editable document.\n\n"
            "Text in images and scans is recognised in 12 languages, including English, Urdu, Hindi, "
            "Arabic, Persian, French, Spanish, German, Portuguese, Russian, Chinese and Japanese, and "
            "up to three can be combined for a page that mixes them. Add up to 10 files at once, fix "
            "anything that was misread, then copy the text or download it as Word, Excel, PowerPoint, "
            "PDF, rich text, HTML, Markdown, CSV or plain text.\n\n"
            "Recognition runs in your browser, so your files are never uploaded. The first time you "
            "read an image, the browser downloads the recognition engine and the language data, which "
            "can take a moment on a slow connection."
        ),
        "faqs": [
            ("Are my images uploaded?",
             "No. The text is recognised on your own device. Only the recognition engine and language "
             "files are downloaded; your images and documents never leave your browser."),
            ("How accurate is it?",
             "Clear, straight, high-contrast text is read very accurately, including text on logos, "
             "banners and posters. Handwriting, very small text, low-light photos and decorative fonts "
             "are harder, so check the result and try the clean-up and layout options if needed."),
            ("What are the limits?",
             "Up to 10 files at a time, images up to 10 MB, documents up to 25 MB and PDFs up to 80 pages."),
        ],
    },
    "duplicate-document-checker": {
        "about": (
            "Duplicate Document Checker finds files that contain the same content, even when they "
            "have different names. Add a batch of PDFs, Word documents, spreadsheets and text files, "
            "and it reads the text inside each one and compares every file with the others.\n\n"
            "Each file is marked as an original, a duplicate or unique, with how similar it is to its "
            "closest match. You choose how similar two files must be to count as duplicates, from 50% "
            "to 100% (90% by default). Open any pair to review the matching passages side by side "
            "before you delete anything, then download the results as an HTML report, a CSV table or "
            "JSON.\n\n"
            "Supported files include PDF, DOCX, DOC, RTF, TXT, Markdown, CSV, TSV, XLSX, XLS, ODS, HTML "
            "and JSON, up to 100 MB in total. Everything is compared in your browser and nothing is "
            "uploaded."
        ),
        "faqs": [
            ("Does it compare file names?",
             "No. Names are ignored. Two files with different names but the same text are reported as "
             "duplicates, and two files with the same name but different text are not."),
            ("Can it find near-duplicates?",
             "Yes. Lower the similarity setting to catch files that were lightly edited, such as a "
             "document saved twice with a few words changed."),
            ("Does it compare images inside documents?",
             "No. It compares the text. A scanned PDF that contains only images has no text to compare; "
             "run it through Extract Text from Image first."),
        ],
    },
    "pdf-to-word": {
        "about": (
            "PDF To Word converts a PDF into a Word (.docx) document you can edit. The default Editable "
            "layout rebuilds each page as a normal document: wrapped lines are joined back into "
            "paragraphs, larger text becomes headings, bullet lines become real lists, tables become "
            "Word tables and pictures stay as pictures. Links stay clickable and landscape pages stay "
            "landscape.\n\n"
            "If you need the page to look exactly like the PDF, choose Exact layout instead: the page "
            "artwork is kept and the text sits in boxes where it was. You can preview the result and "
            "edit the text before you download, convert several PDFs at once into one ZIP, or save as "
            "HTML or plain text.\n\n"
            "Everything is converted in your browser, so your PDF is never uploaded."
        ),
        "faqs": [
            ("Which layout should I choose?",
             "Editable layout is best when you want to change the text, since it flows like a normal "
             "Word document. Exact layout is best when the page must look the same as the PDF."),
            ("Can it convert a scanned PDF?",
             "A scanned PDF holds only pictures of pages, so it comes through as a picture. To get "
             "editable text from it, use Extract Text from Image."),
            ("Will the Word file look exactly like the PDF?",
             "Close, but not always exact. Spacing and line breaks can shift a little in Editable "
             "layout, and charts drawn as shapes appear only in Exact layout."),
        ],
    },
    "pdf-enhance-scan": {
        "about": (
            "Enhance Scanned PDF works in two ways. Clean up a scan turns a photographed or scanned "
            "document into a clear one: the paper goes white, shadows and stains fade, the text gets "
            "darker and sharper, and tilted pages are straightened automatically. Choose colour, grey "
            "or black and white.\n\n"
            "Make it look scanned does the opposite. It gives a digital PDF the look of a page that went "
            "through a scanner, with a slight tilt that varies from page to page, grain, blur, a grey or "
            "colour tone, yellowed paper and dark scanner edges.\n\n"
            "In both modes you can add a text or image watermark and a stamp or signature image, compare "
            "the original with the result side by side, rotate or leave out pages, and choose the "
            "resolution of the new PDF. You can add a PDF or several images (JPG, PNG, WebP) to make one "
            "PDF. Everything happens in your browser and nothing is uploaded."
        ),
        "faqs": [
            ("Can I select or search the text in the new PDF?",
             "No. Each page is saved as an image, so the text can't be selected. To get editable text "
             "from a scan, use Extract Text from Image."),
            ("How does it straighten a tilted page?",
             "It finds the angle at which the lines of text sit level and turns the page by that much. "
             "Pages with no lines of text, such as photos, are left as they are."),
            ("Will the tilt and grain be the same every time?",
             "Yes. The preview and the download match. Choose Shuffle the tilt and grain for a different "
             "random look."),
        ],
    },
    "pdf-to-ppt": {
        "about": (
            "PDF To PowerPoint turns every page of a PDF into a slide in a .pptx file. Where the PDF has "
            "real text, each line becomes a text box you can edit in PowerPoint, Keynote or Google "
            "Slides, with its font size, weight and colour. Drawings and pictures are kept behind the "
            "text, so each slide looks like the page.\n\n"
            "The slide size follows the pages of your PDF, so a widescreen PDF gives widescreen slides "
            "and a document gives portrait slides. A page of a different shape is fitted onto the slide "
            "and centred. You can convert several PDFs at once and download them together as a ZIP.\n\n"
            "The same tool can also save the PDF as Word, HTML, plain text, Markdown or JSON. Files up "
            "to 100 MB are converted in your browser and are never uploaded."
        ),
        "faqs": [
            ("Is the text editable in PowerPoint?",
             "Yes, when the PDF contains real text. A scanned PDF holds only pictures of pages, so its "
             "slides are pictures too; run it through Extract Text from Image first if you need the text."),
            ("Why are some lines in separate text boxes?",
             "Each line of the PDF becomes its own text box so it stays exactly where it was on the page."),
            ("Does it work with password-protected PDFs?",
             "No. Unlock the PDF first with PDF Unlock, then convert it."),
        ],
    },
    "ppt-to-pdf": {
        "about": (
            "PowerPoint To PDF converts a .pptx presentation into a PDF with one page per slide. The "
            "page size matches the slides, so a 16:9 deck gives widescreen pages and a 4:3 deck gives "
            "standard ones. Text, pictures, tables, shapes, colours and backgrounds are drawn as they "
            "appear on the slide.\n\n"
            "The PDF keeps a hidden text layer, so you can search and copy the slide text, and web "
            "links on the slides still work. Turn on high resolution for sharper pages, or include the "
            "speaker notes in the text outputs.\n\n"
            "You can also save a presentation as Word, HTML or plain text, and convert several decks at "
            "once into one ZIP. Files up to 100 MB are converted in your browser and never uploaded."
        ),
        "faqs": [
            ("Does it support old .ppt files?",
             "No, only .pptx. Open a .ppt file in PowerPoint, Keynote or Google Slides and save it as "
             ".pptx first."),
            ("Can I edit the text in the PDF?",
             "Each page is a picture of the slide with a hidden text layer, so you can search and copy "
             "the text but not edit it."),
            ("Will my fonts look the same?",
             "Mostly. If a slide uses a font that isn't on your device, a similar font is used, so line "
             "breaks can shift a little."),
        ],
    },
    "duplicate-image-finder": {
        "about": (
            "Duplicate Image Finder groups photos that look the same, so you can clear out copies "
            "before you share, back up or upload a collection. It compares what each image looks like "
            "rather than its name, so renamed files, resized or re-saved copies, different formats and "
            "copies rotated by 90, 180 or 270 degrees are found too.\n\n"
            "In each group the largest, best-quality copy is marked Keep. Remove the others one by one, "
            "per group or all at once, choose a different copy to keep, or mark a false match as not a "
            "duplicate. Removed images can be restored at any time, and you can rotate images before "
            "you download.\n\n"
            "Add up to 150 MB of images at a time. Everything runs in your browser, so your photos are "
            "never uploaded, and the files on your device are never changed."
        ),
        "faqs": [
            ("Does it delete files from my computer?",
             "No. The tool can't change files on your device. Removing an image only takes it out of "
             "the download, and you download the images you keep as a ZIP or as separate files."),
            ("What does Match strictness do?",
             "It sets how similar two images must be to count as duplicates. Low values find only "
             "near-identical copies; higher values also find edited versions but can group different "
             "photos with plain backgrounds, so check the preview."),
            ("Why was a file skipped?",
             "The browser could not open it. This happens with some HEIC and TIFF files, damaged "
             "files and images over 120 megapixels. The Skipped files list shows the reason."),
        ],
    },
    "webcam-test": {
        "about": (
            "Webcam Test checks that your camera and microphone work before a call, class or "
            "interview. Turn the camera on to see a live preview with its resolution and frame rate, "
            "pick a different camera or microphone, and record a few seconds of your voice to hear "
            "how you sound.\n\n"
            "Improve the picture live with one-tap looks or detailed adjustments such as brightness, "
            "contrast, sharpness and colour, and hold Compare to see the original. Take photos or "
            "record videos of up to 15 minutes, with or without sound, and download them. A quality "
            "test measures your live camera, and a security check reviews the connection, the "
            "permissions and the camera sources.\n\n"
            "Everything runs in your browser. Photos and recordings stay in the tab's memory until you "
            "download them, and the camera and microphone turn off when you switch them off or leave "
            "the page."
        ),
        "faqs": [
            ("Why can't the tool see my camera?",
             "Your browser asks for permission the first time. If you blocked it, allow the camera in "
             "the site settings next to the address bar, then try again. Also close other apps that "
             "may be using the camera, such as a video call."),
            ("Are my photos and videos uploaded?",
             "No. They are made and kept in your browser and are only saved when you download them. "
             "Closing or resetting the tool clears them."),
            ("Does it record sound?",
             "Only when the Microphone switch is on. With it off, recordings are silent."),
        ],
    },
    "online-notepad": {
        "about": (
            "Online Notepad is a free notepad in your browser for quick notes, drafts and lists. Your "
            "notes save automatically as you type and are still there when you come back on the same "
            "browser, with no sign-up.\n\n"
            "Keep separate notes in tabs, show up to five side by side, and format text with fonts, "
            "headings, colours, lists, links and tables. Find and replace, a word and character count, "
            "special characters and full screen are built in. Save a checkpoint to go back to after a "
            "bad edit, and find closed notes again in the browser library.\n\n"
            "Download any note as a Word document, web page, Markdown, plain text or PDF, or back up "
            "every tab in one file. You can also open text, Markdown, CSV, HTML and JSON files."
        ),
        "faqs": [
            ("Where are my notes saved?",
             "In this browser on this device. They are not sent to a server, so they won't appear on "
             "another device, and clearing your browser's site data deletes them. Use Tools, then Back "
             "up all tabs, to keep a copy."),
            ("What is the difference between Save and Save as?",
             "Your notes save automatically. Save sets a checkpoint you can reset to later, and Save "
             "as downloads a copy as a Word, HTML, Markdown, text or PDF file."),
            ("Can I open a Word file?",
             "Not yet. Save it as text or HTML in Word first, then open it here."),
        ],
    },
    "online-word-editor": {
        "about": (
            "Online Word Editor is a free word processor in your browser with a familiar ribbon. Write "
            "letters, reports and assignments with fonts, styles, lists, tables, pictures, page "
            "breaks, headers and footers, and page size and margins, then print or download the "
            "result.\n\n"
            "Open Word (.docx) and OpenDocument (.odt) files, as well as HTML, Markdown and text. "
            "Save as Word (.docx), a Word template (.dotx), Rich Text (.rtf), OpenDocument (.odt), "
            "PDF, HTML, Markdown or text. Your documents also save automatically in this browser, so "
            "you can close the tab and carry on later.\n\n"
            "Everything runs in your browser and nothing is uploaded. Complex Word layouts, such as "
            "text boxes and tracked changes, may look different after opening, so check the document "
            "before you send it."
        ),
        "faqs": [
            ("Where are my documents saved?",
             "In this browser on this device, and only there. They are not uploaded, so they won't "
             "appear on another device, and clearing your browser's site data deletes them. Save as a "
             "file to keep a copy."),
            ("Can I open and save Word documents?",
             "Yes. Open .docx files and save as .docx, and the result opens in Microsoft Word, Google "
             "Docs and LibreOffice. Very complex layouts may change slightly."),
            ("How do I make a PDF?",
             "Choose Save as, then PDF. Your browser's print dialog opens; pick Save as PDF as the "
             "printer."),
        ],
    },
    "png-to-dng": {
        "about": (
            "PNG To DNG Converter turns PNG images into DNG files, the open raw format from Adobe that "
            "Lightroom, Photoshop and most other raw photo editors open. Use it when an editor or "
            "workflow accepts only raw files.\n\n"
            "Choose 16-bit or 8-bit output. 16-bit PNGs keep their full precision, and transparent areas "
            "are filled with the background colour you pick, since DNG has no transparency. Convert one "
            "image or a whole batch and download the DNG files one by one or together as a ZIP.\n\n"
            "Images up to 50 megapixels are converted in your browser, so nothing is uploaded."
        ),
        "faqs": [
            ("Does converting to DNG improve the image?",
             "No. A DNG made from a PNG has the same pixels as the PNG. It does not add the extra detail "
             "a camera raw file has; it lets raw-only software open the image."),
            ("What happens to transparency?",
             "DNG has no transparency, so transparent areas are filled with the background colour you "
             "choose."),
            ("Should I choose 8-bit or 16-bit?",
             "16-bit gives editors more room for strong adjustments and keeps the precision of 16-bit "
             "PNGs. 8-bit files are half the size."),
        ],
    },
    "html-beautifier": {
        "about": (
            "HTML Beautifier turns minified or messy HTML into neatly indented code that is easy to "
            "read and edit. It reads the HTML with a real parser rather than splitting on angle "
            "brackets, so it gets the hard cases right.\n\n"
            "Content inside <pre> and <textarea> is left exactly as written, because spacing there is "
            "visible on the page. Scripts and styles are kept intact and only re-indented as a block. "
            "Inline tags such as links, bold and span stay inside their line of text, so the page "
            "renders the same as before. Tags HTML lets you leave open, like <li>, <p> and <td>, are "
            "closed in the right place, and attribute values are copied as written.\n\n"
            "Choose the indent size or tabs, remove comments, or put long attribute lists on separate "
            "lines, then copy or download the result."
        ),
        "faqs": [
            ("Will beautifying change how my page looks?",
             "No. Whitespace between block elements does not affect rendering, and the tool leaves "
             "<pre>, <textarea> and inline text alone so their spacing is kept."),
            ("What is the difference from the HTML Formatter?",
             "The HTML Formatter puts every tag on its own line with a simple indent. The Beautifier "
             "understands HTML structure, keeps inline text together and leaves scripts, styles and "
             "preformatted text intact."),
            ("Is my code uploaded or stored?",
             "Your HTML is sent to our server only to format it and is not stored."),
        ],
    },
    "seo-content-grader": {
        "about": (
            "SEO Content Grader checks an article against the guidelines Google and Yoast use for "
            "on-page SEO. Write or paste your content, set the focus keyphrase and the type of page, and "
            "it grades the keyphrase in the title, introduction, headings, slug and meta description, "
            "keyphrase density, text length for that page type, links, images and alt text.\n\n"
            "Readability is graded too: sentence and paragraph length, passive voice, transition words "
            "and subheading spacing. A built-in proofreader flags spelling and grammar, and a Google "
            "preview shows how the title and description may appear on desktop and mobile.\n\n"
            "The analysis runs in your browser and the article is never uploaded. Download the results "
            "as a PDF report, or the finished content as HTML."
        ),
        "faqs": [
            ("How is this different from the SEO Content & Keyword Analyzer?",
             "The Keyword Analyzer counts how often several keywords appear. The Grader focuses on one "
             "keyphrase and scores the whole article, including readability, meta tags and a Google "
             "preview."),
            ("Will Google show my title and description exactly as previewed?",
             "Not always. Google may rewrite titles and descriptions that do not match the page, so the "
             "preview is an approximation."),
            ("Is my article uploaded?",
             "No. Everything runs in your browser and nothing is stored."),
        ],
    },
    "seo-content-analyzer": {
        "about": (
            "SEO Content & Keyword Analyzer checks an article against the keywords you are targeting "
            "before you publish. Paste your content straight from Word or Google Docs, or open a "
            "DOCX, PDF, TXT or Markdown file, then list your keywords.\n\n"
            "For each keyword it shows whether it was found, how many times, and its density. It also "
            "lists your H1, H2 and H3 headings, every link and its anchor text, and every image and "
            "whether it has alt text. Word count, sentences, paragraphs and reading time are counted "
            "too. Matching ignores case and treats hyphens and dashes as spaces.\n\n"
            "Your content stays in your browser. Opening a Word or PDF file downloads a small reader "
            "library, but the file itself is never uploaded."
        ),
        "faqs": [
            ("What keyword density should I aim for?",
             "There is no fixed target. Use the keyword where it reads naturally, especially in the "
             "title, the first paragraph and a heading, and avoid repeating it just to raise the number."),
            ("Does it count plurals and variations?",
             "No. It matches the exact phrase, ignoring case and punctuation. Add each variation you "
             "care about as its own keyword."),
            ("Is my content uploaded?",
             "No. The analysis happens in your browser and nothing is stored."),
        ],
    },
    "video-to-gif-converter": {
        "about": (
            "Video to GIF Converter turns a clip from any video your browser can play into an "
            "animated GIF. Trim the exact seconds you want, choose the size and frame rate, and "
            "download the result. It works with MP4, WebM, MOV and more, with no sign up, no "
            "watermark and no email required.\n\n"
            "The colours are picked from your own footage rather than from a fixed set, which is "
            "what keeps skies, skin tones and gradients looking smooth instead of banded. There is "
            "also an option to store only the part of the picture that moves between frames, which "
            "cuts the file size dramatically on clips with a still background.\n\n"
            "Your video is decoded by your own browser and never uploaded, so even a private "
            "recording stays on your device. Nothing is sent to a server and nothing is stored."
        ),
        "faqs": [
            ("Is my video uploaded anywhere?",
             "No. Your browser decodes the video and builds the GIF on your own device. The file "
             "never reaches a server, so nothing is uploaded, stored or seen by anyone else."),
            ("What video formats can I use?",
             "Anything your browser can play, which normally covers MP4 (H.264), WebM and MOV. If a "
             "file will not load, it is usually an unusual codec rather than the container, and "
             "re-saving it as MP4 will fix it."),
            ("Why is there a size limit?",
             "Everything runs in your browser using your device's memory, so the limits keep the "
             "page from running out of it. A GIF also grows with frames multiplied by width and "
             "height, so the meter shows how close your settings are to a sensible file."),
            ("How do I make the GIF smaller?",
             "Lower the resolution first, then the frame rate, then shorten the clip. Leaving the "
             "option to store only what moves switched on makes a big difference when the "
             "background is still, and a lower quality setting uses fewer colours."),
            ("Why does the frame rate change slightly?",
             "GIF stores the delay between frames in hundredths of a second, so only certain frame "
             "rates are exact. The tool shows the real frame rate you will get and captures the "
             "frames to match, so the GIF plays at true speed."),
        ],
    },
    "email-signature-generator": {
        "about": (
            "Email Signature Generator is a free online signature maker that builds a polished, "
            "professional sign off for Gmail, Outlook, Apple Mail, Thunderbird and any other client "
            "that accepts HTML. Choose from 15 templates, add your photo and company logo, set your "
            "brand colours, and watch the signature update as you type.\n\n"
            "The markup it produces is written the way email actually renders: tables instead of "
            "flexbox, inline styles instead of a stylesheet, and a solid colour behind every gradient "
            "so Outlook still looks right. Your photo and logo are embedded in the signature itself "
            "and resized as they are added, so there is no image to host, no link that can break, and "
            "no risk of Gmail clipping the message because the file was too heavy.\n\n"
            "Everything runs on your device. Your name, contact details, photo and logo are never "
            "uploaded, and there is no sign up, no watermark and no limit."
        ),
        "faqs": [
            ("How do I add this signature to Gmail?",
             "Click Copy signature, then open Gmail and go to Settings, See all settings, General, "
             "Signature. Create a signature, paste into the box, and click Save changes at the bottom "
             "of the page."),
            ("How do I add it to Outlook?",
             "Click Copy signature, then in desktop Outlook go to File, Options, Mail, Signatures, or "
             "on the web go to Settings, Mail, Compose and reply. Paste it in and save. Outlook ignores "
             "rounded corners and gradients, so a circular photo appears square there, but the layout "
             "and colours stay intact."),
            ("Will my photo and logo show for the people I email?",
             "Yes. Both are embedded directly in the signature rather than linked from a website, so "
             "there is nothing to host and no link that can expire. They are also resized as you upload "
             "them, because Gmail clips any message over roughly 102 KB and an untouched phone photo "
             "would pass that on its own."),
            ("Is my information uploaded anywhere?",
             "No. The whole tool runs in your browser, so your details, photo and logo never leave your "
             "device. Nothing is uploaded or stored."),
            ("Why does my signature look different in Outlook?",
             "Outlook on Windows renders email with Microsoft Word, which ignores rounded corners, "
             "gradients and flexbox. This tool avoids flexbox entirely and puts a solid colour behind "
             "every gradient, so the worst you will see is square corners instead of round ones."),
        ],
    },
    "estimate-generator": {
        "about": (
            "Estimate Generator helps you price a job or project before the work starts. Add your business, the client and the project, then list the work as line items. Extras can be marked as optional, so the client sees them without them being added to the total, and you can ask for a deposit on acceptance.\n\n"
            "Choose from 15 designs, set an accent colour, add your logo and a drawn, typed or uploaded signature, and attach up to four reference images and links. Download the finished document as a PDF, a Word file, a PNG or JPG image, a CSV of the lines or a web page, or print it.\n\n"
            "Everything is made in your browser and nothing is uploaded. Your draft saves automatically in this browser, and Saved keeps copies you can reopen later; export a backup file to keep one elsewhere."
        ),
        "faqs": [
            ("What is the difference between an estimate and a quote?",
             "An estimate is an approximate price that may change once the work starts. A quote is a firm price for the listed work, usually valid until a set date."),
            ("How do optional items work?",
             "Items marked as optional appear in their own section. The main total leaves them out, and the summary also shows the total with them, so the client can compare."),
            ("Is my estimate uploaded anywhere?",
             "No. It is made and saved in this browser. Clearing your browser data removes saved drafts, so export a backup if you need a permanent copy."),
        ],
    },
    "quote-generator": {
        "about": (
            "Quote Generator creates a clear, professional price quote for a client. Add your details, the client and the project, set how long the price is valid, and list the items. Optional add-ons are shown separately from the main total, and you can ask for a deposit when the quote is accepted. When the client says yes, turn the quote into an invoice in one click.\n\n"
            "Choose from 15 designs, set an accent colour, add your logo and a drawn, typed or uploaded signature, and attach up to four reference images and links. Download the finished document as a PDF, a Word file, a PNG or JPG image, a CSV of the lines or a web page, or print it.\n\n"
            "Everything is made in your browser and nothing is uploaded. Your draft saves automatically in this browser, and Saved keeps copies you can reopen later; export a backup file to keep one elsewhere."
        ),
        "faqs": [
            ("What is the difference between a quote and an invoice?",
             "A quote is a price offered before work starts. When the client accepts, use Turn into an invoice to request payment with a due date."),
            ("Why is the PDF an image rather than text?",
             "The PDF is built from a high-resolution picture so it matches the preview exactly in every design. For selectable text, choose Print and then Save as PDF in your browser."),
            ("Is a quote legally binding?",
             "A quote is usually an offer, and once the client accepts it in writing it can become an agreement, depending on its wording and where you work. This tool does not give legal advice."),
        ],
    },
    "purchase-order-generator": {
        "about": (
            "Purchase Order Generator lets you send a supplier a formal order. Add your company as the buyer, the vendor and the delivery address, set the PO number, order date, requested delivery date and payment terms, then list what you are buying with quantities and unit costs. Tax and shipping are added to the total.\n\n"
            "Choose from 15 designs, set an accent colour, add your logo and a drawn, typed or uploaded signature, and attach up to four reference images and links. Download the finished document as a PDF, a Word file, a PNG or JPG image, a CSV of the lines or a web page, or print it.\n\n"
            "Everything is made in your browser and nothing is uploaded. Your draft saves automatically in this browser, and Saved keeps copies you can reopen later; export a backup file to keep one elsewhere."
        ),
        "faqs": [
            ("What is the difference between a PO and an invoice?",
             "A purchase order is the buyer's request to buy. An invoice is the seller's request for payment. Use this tool when ordering, and an invoice when billing."),
            ("Can I add reference images and links?",
             "Yes. Upload up to four images and add reference links. They appear in a References section after the totals in every export."),
            ("Is my document uploaded anywhere?",
             "No. It is made and saved in this browser. Clearing your browser data removes saved drafts, so export a backup if you need a permanent copy."),
        ],
    },
    "credit-note-generator": {
        "about": (
            "Credit Note Generator lets you issue a credit note when you need to correct an invoice, accept a return or reduce what a customer owes. Enter the original invoice number so the credit is easy to match, explain the reason, and list the credited items with any tax, discount or shipping.\n\n"
            "Choose from 15 designs, set an accent colour, add your logo and a drawn, typed or uploaded signature, and attach up to four reference images and links. Download the finished document as a PDF, a Word file, a PNG or JPG image, a CSV of the lines or a web page, or print it.\n\n"
            "Everything is made in your browser and nothing is uploaded. Your draft saves automatically in this browser, and Saved keeps copies you can reopen later; export a backup file to keep one elsewhere."
        ),
        "faqs": [
            ("When should I issue a credit note?",
             "Issue one when you need to correct an invoice, process a return, or reduce an amount owed. Enter the original invoice number so the credit is easy to match."),
            ("Can I add reference images and links?",
             "Yes. Upload up to four images and add reference links. They appear in a References section after the totals in every export."),
            ("Is my document uploaded anywhere?",
             "No. It is made and saved in this browser. Clearing your browser data removes saved drafts, so export a backup if you need a permanent copy."),
        ],
    },
    "proforma-invoice-generator": {
        "about": (
            "Proforma Invoice Generator creates the preliminary invoice that buyers, banks and customs often ask for before a sale is final. Add the seller, the buyer, the ship-to address and the shipment details, list the goods, and show tax, discount, shipping and any advance payment due.\n\n"
            "Choose from 15 designs, set an accent colour, add your logo and a drawn, typed or uploaded signature, and attach up to four reference images and links. Download the finished document as a PDF, a Word file, a PNG or JPG image, a CSV of the lines or a web page, or print it.\n\n"
            "Everything is made in your browser and nothing is uploaded. Your draft saves automatically in this browser, and Saved keeps copies you can reopen later; export a backup file to keep one elsewhere."
        ),
        "faqs": [
            ("Is a proforma invoice a tax invoice?",
             "No. A proforma is a preliminary document, often used for customs, banking or an advance payment. Issue a commercial invoice when the sale is final."),
            ("Can I add reference images and links?",
             "Yes. Upload up to four images and add reference links. They appear in a References section after the totals in every export."),
            ("Is my document uploaded anywhere?",
             "No. It is made and saved in this browser. Clearing your browser data removes saved drafts, so export a backup if you need a permanent copy."),
        ],
    },
    "sales-order-generator": {
        "about": (
            "Sales Order Generator confirms a customer's order in writing: what they are buying, the price and when it will be delivered. Add your business, the customer and the delivery address, the customer's PO or reference, and the items, with tax, discount and shipping.\n\n"
            "Choose from 15 designs, set an accent colour, add your logo and a drawn, typed or uploaded signature, and attach up to four reference images and links. Download the finished document as a PDF, a Word file, a PNG or JPG image, a CSV of the lines or a web page, or print it.\n\n"
            "Everything is made in your browser and nothing is uploaded. Your draft saves automatically in this browser, and Saved keeps copies you can reopen later; export a backup file to keep one elsewhere."
        ),
        "faqs": [
            ("What is the difference between a sales order and an invoice?",
             "A sales order confirms what the customer ordered and when it will be delivered. An invoice asks for payment. Use the sales order to lock in the order, then invoice when you are ready to collect."),
            ("Can I add reference images and links?",
             "Yes. Upload up to four images and add reference links. They appear in a References section after the totals in every export."),
            ("Is my document uploaded anywhere?",
             "No. It is made and saved in this browser. Clearing your browser data removes saved drafts, so export a backup if you need a permanent copy."),
        ],
    },
    "work-order-generator": {
        "about": (
            "Work Order Generator describes and authorises a job before it starts. Add the customer, the job site and the work details, set the scheduled date, and list labour and materials with quantities and rates. Tax is added to the total.\n\n"
            "Choose from 15 designs, set an accent colour, add your logo and a drawn, typed or uploaded signature, and attach up to four reference images and links. Download the finished document as a PDF, a Word file, a PNG or JPG image, a CSV of the lines or a web page, or print it.\n\n"
            "Everything is made in your browser and nothing is uploaded. Your draft saves automatically in this browser, and Saved keeps copies you can reopen later; export a backup file to keep one elsewhere."
        ),
        "faqs": [
            ("What is the difference between a work order and an invoice?",
             "A work order authorises and describes the job. An invoice requests payment after the work. Use the work order to start the job, then invoice when you are ready to collect."),
            ("Can I add reference images and links?",
             "Yes. Upload up to four images and add reference links. They appear in a References section after the totals in every export."),
            ("Is my document uploaded anywhere?",
             "No. It is made and saved in this browser. Clearing your browser data removes saved drafts, so export a backup if you need a permanent copy."),
        ],
    },
    "packing-slip-generator": {
        "about": (
            "Packing Slip Generator lists what is inside a shipment, so the receiver can check it on arrival. Add the shipper, the delivery address, the ship date, carrier and tracking number, then list each item with its SKU and the quantities ordered and shipped. Backorders are worked out for you, and no prices are shown.\n\n"
            "Choose from 15 designs, set an accent colour, add your logo and a drawn, typed or uploaded signature, and attach up to four reference images and links. Download the finished document as a PDF, a Word file, a PNG or JPG image, a CSV of the lines or a web page, or print it.\n\n"
            "Everything is made in your browser and nothing is uploaded. Your draft saves automatically in this browser, and Saved keeps copies you can reopen later; export a backup file to keep one elsewhere."
        ),
        "faqs": [
            ("Does a packing slip show prices?",
             "No. A packing slip lists what is in the shipment, with quantities but no prices. Use an invoice to request payment."),
            ("Can I add reference images and links?",
             "Yes. Upload up to four images and add reference links. They appear in a References section after the totals in every export."),
            ("Is my document uploaded anywhere?",
             "No. It is made and saved in this browser. Clearing your browser data removes saved drafts, so export a backup if you need a permanent copy."),
        ],
    },
    "timesheet-generator": {
        "about": (
            "Timesheet Generator records the hours worked over a period. Add your business and who the timesheet is for, set the period, and add a line for each day or task with the hours and the rate. Totals and any tax are worked out as you type.\n\n"
            "Choose from 15 designs, set an accent colour, add your logo and a drawn, typed or uploaded signature, and attach up to four reference images and links. Download the finished document as a PDF, a Word file, a PNG or JPG image, a CSV of the lines or a web page, or print it.\n\n"
            "Everything is made in your browser and nothing is uploaded. Your draft saves automatically in this browser, and Saved keeps copies you can reopen later; export a backup file to keep one elsewhere."
        ),
        "faqs": [
            ("What is the difference between a timesheet and an invoice?",
             "A timesheet records hours and rates for a period. An invoice requests payment. Use the timesheet to record time, then invoice when you are ready to collect."),
            ("Can I add reference images and links?",
             "Yes. Upload up to four images and add reference links. They appear in a References section after the totals in every export."),
            ("Is my document uploaded anywhere?",
             "No. It is made and saved in this browser. Clearing your browser data removes saved drafts, so export a backup if you need a permanent copy."),
        ],
    },
    "payslip-generator": {
        "about": (
            "Payslip Generator creates a payslip for an employee in any country and currency. Add the employer, the employee and the employment details, set the pay period and pay date, then list earnings and deductions. Gross pay, total deductions and net pay are worked out, and net pay is also written out in words.\n\n"
            "Choose from 15 designs, set an accent colour, add your logo and a drawn, typed or uploaded signature, and attach up to four reference images and links. Download the finished document as a PDF, a Word file, a PNG or JPG image, a CSV of the lines or a web page, or print it.\n\n"
            "Everything is made in your browser and nothing is uploaded. Your draft saves automatically in this browser, and Saved keeps copies you can reopen later; export a backup file to keep one elsewhere."
        ),
        "faqs": [
            ("Does this payslip calculate tax for my country?",
             "No. It works for any country, but it does not calculate income tax, social security or other statutory deductions. Enter the amounts from your payroll calculation as deduction lines, and the tool adds them up."),
            ("Which currencies can I use?",
             "Choose any currency from the list. Net pay is written out in words for currencies with a known written name. For other currencies, the amount is shown in figures only."),
            ("Is my document uploaded anywhere?",
             "No. It is made and saved in this browser. Clearing your browser data removes saved drafts, so export a backup if you need a permanent copy."),
        ],
    },
    "account-statement-generator": {
        "about": (
            "Account Statement Generator summarises a customer's account over a period. Set the opening balance, add each invoice as a charge and each payment received, and the running balance and the balance due are worked out for you.\n\n"
            "Choose from 15 designs, set an accent colour, add your logo and a drawn, typed or uploaded signature, and attach up to four reference images and links. Download the finished document as a PDF, a Word file, a PNG or JPG image, a CSV of the lines or a web page, or print it.\n\n"
            "Everything is made in your browser and nothing is uploaded. Your draft saves automatically in this browser, and Saved keeps copies you can reopen later; export a backup file to keep one elsewhere."
        ),
        "faqs": [
            ("What is the difference between a statement and an invoice?",
             "An invoice bills one sale. A statement summarises several invoices, payments and the balance due over a period."),
            ("Can I add reference images and links?",
             "Yes. Upload up to four images and add reference links. They appear in a References section after the totals in every export."),
            ("Is my document uploaded anywhere?",
             "No. It is made and saved in this browser. Clearing your browser data removes saved drafts, so export a backup if you need a permanent copy."),
        ],
    },
    "passport-photo-maker": {
        "about": (
            "Passport Photo Maker turns an ordinary photo into a passport, visa or ID photo. Pick the country or form, from the US, UK, EU and Schengen, Canada, India, China and more, or set a custom size, and the crop and head guides follow that form's rules.\n\n"
            "Fix the lighting and colour, replace the background with a plain colour, add a border, then lay the photos out on standard photo paper or A4 to print at home or at a print shop. Each country has exact rules, so check the official instructions before you submit.\n\n"
            "Everything runs in your browser. Your photo is never uploaded."
        ),
        "faqs": [
            ("Which countries and forms are included?",
             "Presets cover passport and visa photos for the US, Canada, the UK, the EU and Schengen area, Germany, Australia, New Zealand, China, India, Japan, South Korea, Mexico, the UAE and the Philippines, plus common exam and ID card sizes. Use Custom size for any other form."),
            ("Can I print several photos on one sheet?",
             "Yes. The Print step lays copies out on standard photo paper or A4, ready to print at home or at a print shop."),
            ("Is my photo uploaded?",
             "No. The photo is edited in your browser and is only saved when you download it."),
        ],
    },
    "invoice-generator": {
        "about": (
            "Invoice Generator is a free online tool that helps freelancers, small businesses and "
            "agencies create professional invoices in minutes. Add your logo, your business and client "
            "details, and as many line items as you need, then download a clean PDF ready to send.\n\n"
            "Totals are calculated for you as you type, including tax, discount, shipping, amount paid "
            "and the balance due. You can pick from dozens of world currencies so the invoice fits your "
            "client wherever they are.\n\n"
            "Everything runs in your browser, so your billing details are never uploaded or stored. There "
            "is no sign up and no cost, and you can create as many invoices as you like."
        ),
        "faqs": [
            ("Is the Invoice Generator free?",
             "Yes, it is completely free with no sign up and no limit on how many invoices you create."),
            ("Is my invoice data uploaded anywhere?",
             "No. The tool runs entirely in your browser, so your business and client details are never uploaded or stored."),
            ("Can I add my logo and choose a currency?",
             "Yes. You can upload your logo and pick from dozens of currencies so the invoice matches your business."),
            ("What format is the invoice downloaded in?",
             "Your invoice is generated as a clean PDF with selectable text, ready to email or print."),
        ],
    },
    "resume-builder": {
        "about": (
            "Resume Builder is a free online tool for creating a clean, modern, professional resume in "
            "minutes. Fill in your details, add your experience, education and skills, optionally add a "
            "photo, and watch a live preview update as you type.\n\n"
            "When you are ready, download a print ready PDF with crisp, selectable text and automatic "
            "page breaks for longer resumes. The layout is designed to be clear and easy for recruiters "
            "and applicant tracking systems to read.\n\n"
            "Everything runs in your browser, so your personal information is never uploaded or stored. "
            "There is no sign up and no cost."
        ),
        "faqs": [
            ("Is the Resume Builder free?",
             "Yes, it is completely free to use, with no sign up and no watermark on your resume."),
            ("Is my personal information uploaded?",
             "No. The Resume Builder runs entirely in your browser, so your details and photo never leave your device."),
            ("Can I add a photo to my resume?",
             "Yes. You can upload a passport or profile photo, which is embedded in your resume and never uploaded to a server."),
            ("What format is the resume downloaded in?",
             "Your resume downloads as a print ready PDF with selectable text and automatic page breaks."),
        ],
    },
    "image-compressor": {
        "about": (
            "Image Compressor is a free online tool that reduces the file size of your JPG, PNG and "
            "WebP images without a noticeable drop in quality. Large images slow down websites, eat up "
            "storage and make email attachments bounce — compressing them fixes all three.\n\n"
            "Our compressor uses smart quality optimization to strip unnecessary data while preserving "
            "the visual detail that matters. You control the compression level, so you can trade a "
            "little more quality for a much smaller file, or keep things crisp. You can compress a "
            "single photo or batch-compress dozens at once and download them together as a ZIP.\n\n"
            "Everything runs in your browser session and your images are deleted automatically within "
            "10 minutes — no account, no watermark, and no limits."
        ),
        "faqs": [
            ("How much can Image Compressor reduce my file size?",
             "Most photos shrink by 40–80% depending on the original quality and the compression level you choose. JPGs and PNGs with lots of flat color compress the most."),
            ("Will compressing reduce the quality of my image?",
             "A little — but with the default settings the difference is almost invisible to the eye while the file gets dramatically smaller. Raise the quality slider if you need maximum fidelity."),
            ("Can I compress multiple images at once?",
             "Yes. Upload as many as you like, compress them in one click, and download them all together as a ZIP file."),
        ],
    },
    "pdf-merge": {
        "about": (
            "PDF Merge lets you combine several PDF files into one organized document, completely free "
            "and online. It is perfect for joining scanned pages, bundling invoices, assembling a report "
            "from multiple sources, or merging contract pages into a single file to send.\n\n"
            "Just upload your PDFs, drag them into the order you want, and click Merge. The pages are "
            "stitched together in sequence into a brand-new PDF that you can download instantly.\n\n"
            "No software to install and no sign-up required. Your files are processed securely and "
            "removed from our servers automatically within 10 minutes."
        ),
        "faqs": [
            ("Can I choose the order pages appear in the merged PDF?",
             "Yes. Arrange the uploaded files in any order before merging and the final document follows that exact sequence."),
            ("Is there a limit to how many PDFs I can merge?",
             "You can merge many files at once. Each individual file can be up to 50 MB."),
            ("Will merging change the quality of my PDFs?",
             "No. Pages are copied as-is, so text stays sharp and selectable and images keep their original resolution."),
        ],
    },
    "pdf-split": {
        "about": (
            "PDF Split breaks a single PDF into separate files — either one file per page or a specific "
            "range you choose (for example 1-3,5). It is the fastest way to pull a chapter out of a "
            "large document, separate scanned receipts, or share just the pages someone needs.\n\n"
            "Upload your PDF, tell us which pages to extract, and download the results individually or "
            "as a ZIP. Free, online, and private — files auto-delete within 10 minutes."
        ),
        "faqs": [
            ("How do I select specific pages to split?",
             "Enter a page range like 1-3,5 in the range field. Leave it blank to split every page into its own PDF."),
            ("Does splitting keep the original formatting?",
             "Yes. Each extracted page is identical to the source — text, fonts and images are preserved exactly."),
        ],
    },
    "pdf-compress": {
        "about": (
            "PDF Compress reduces the size of bulky PDF files so they are easier to email, upload and "
            "store. It works by compressing the internal streams and cleaning out unused objects, "
            "shrinking the file while keeping your pages readable.\n\n"
            "It is ideal for large scanned documents, image-heavy presentations and PDFs that exceed an "
            "upload limit. Upload, click compress, and download a lighter file in seconds — free, "
            "private, and with automatic file deletion."
        ),
        "faqs": [
            ("How much smaller will my PDF get?",
             "Savings vary by document. Text-only PDFs may shrink modestly, while scanned or image-heavy PDFs often compress significantly. The result shows the exact size saved."),
            ("Will compression make my PDF blurry?",
             "Text and vector content stay crisp. The tool focuses on removing redundancy and optimizing streams rather than aggressively downsampling content."),
        ],
    },
    "qr-code-generator": {
        "about": (
            "QR Code Generator turns any link, text, or contact detail into a scannable QR code in "
            "seconds. QR codes are everywhere — on menus, posters, packaging and business cards — "
            "because anyone can open them with a phone camera.\n\n"
            "Enter your URL or text, customize the foreground and background colors to match your brand, "
            "pick a size, and download a high-resolution PNG ready to print or share. It is free, "
            "unlimited, and requires no sign-up."
        ),
        "faqs": [
            ("Do the QR codes I generate ever expire?",
             "No. The codes are static, so they keep working forever and never expire as long as the link they point to is live."),
            ("Can I customize the colors of my QR code?",
             "Yes. Choose any foreground and background color. Keep good contrast so cameras can scan it reliably."),
            ("Can I use these QR codes commercially?",
             "Absolutely. The QR codes you generate are yours to use on products, marketing and anything else, free of charge."),
        ],
    },
    "word-counter": {
        "about": (
            "Word Counter instantly counts the words, characters, sentences and paragraphs in your text "
            "and estimates reading time. It is a must-have for writers, students, marketers and SEO "
            "professionals who need to hit a specific length — essays, meta descriptions, tweets, "
            "articles or assignments.\n\n"
            "Just paste your text and the statistics update right away. Nothing is uploaded or stored, "
            "so even sensitive drafts stay completely private on your device."
        ),
        "faqs": [
            ("How is reading time calculated?",
             "Reading time is based on an average adult reading speed of about 200 words per minute."),
            ("Is my text saved or sent anywhere?",
             "No. Counting happens in your browser session and your text is never stored, making it safe for confidential writing."),
        ],
    },
    "json-formatter": {
        "about": (
            "JSON Formatter cleans up and pretty-prints messy or minified JSON so it is easy to read and "
            "debug. It re-indents your data with consistent spacing and validates the structure as it "
            "goes, flagging syntax errors.\n\n"
            "It is built for developers working with APIs, config files and logs. Paste your JSON, choose "
            "an indent size, and copy the beautifully formatted result. Free, instant and private."
        ),
        "faqs": [
            ("Does JSON Formatter validate my JSON?",
             "Yes. If your JSON has a syntax error the tool tells you instead of producing broken output, so it doubles as a quick validator."),
            ("Can it handle large JSON files?",
             "It comfortably formats large payloads. Processing happens locally in your session for speed and privacy."),
        ],
    },
    "background-remover": {
        "about": (
            "Background Remover uses AI to automatically detect the subject in your photo and erase "
            "the background, leaving a clean transparent PNG. It works on people, products, animals "
            "and objects — even tricky edges like hair — with no manual tracing.\n\n"
            "Everything runs privately in your own browser: your image never leaves your device and "
            "nothing is uploaded to a server. After removing the background you can place your subject "
            "on a solid color or your own custom background image, then download the result.\n\n"
            "The first time you use it, a small AI model (~40 MB) downloads to your browser and is "
            "cached for instant use afterwards. Free, unlimited and completely private."
        ),
        "faqs": [
            ("Is my image uploaded to a server?",
             "No. The AI runs entirely in your browser, so your photo never leaves your device — it is completely private."),
            ("What kinds of images work?",
             "It handles most subjects — people, products, animals and objects — including detailed edges. Clear separation between subject and background gives the best results."),
            ("Can I add a new background after removing the old one?",
             "Yes. Once the background is removed you can drop your subject onto a solid color or upload your own background image, then download the final PNG."),
            ("Why is the first run slower?",
             "On first use a ~40 MB AI model downloads to your browser. It is cached afterwards, so later removals start instantly."),
        ],
    },
    "image-resize": {
        "about": (
            "Image Resize changes the pixel dimensions of your images to an exact width and height, with "
            "an option to keep the aspect ratio so nothing looks stretched. Resize photos for social "
            "media, thumbnails, profile pictures or website assets in seconds.\n\n"
            "Upload, enter your target size, and download the result. Free, unlimited and private."
        ),
        "faqs": [
            ("Will resizing distort my image?",
             "Not if you keep the aspect ratio enabled — the image scales proportionally. Disable it only when you need an exact, non-proportional size."),
            ("Can I enlarge a small image?",
             "Yes, though enlarging beyond the original resolution can look soft, since there is no extra detail to add."),
        ],
    },
    "jpg-to-pdf": {
        "about": (
            "JPG to PDF converts one or more images into a single PDF document. It is the easiest way to "
            "turn photos, scans or screenshots into a tidy, shareable PDF — great for receipts, ID "
            "documents, portfolios and homework.\n\n"
            "Upload your images, arrange them in order, and download a combined PDF. Free, online, with "
            "automatic file deletion."
        ),
        "faqs": [
            ("Can I combine several images into one PDF?",
             "Yes. Upload multiple images and they are placed onto sequential pages in a single PDF, in the order you arrange them."),
            ("Which image formats can I convert?",
             "JPG, JPEG, PNG and WebP images are all supported."),
        ],
    },
    "password-generator": {
        "about": (
            "Password Generator creates strong, random passwords that are hard to guess and crack. Reusing "
            "weak passwords is one of the biggest security risks online — a unique random password for "
            "every account is the simplest way to protect yourself.\n\n"
            "Choose a length and whether to include digits and symbols, then generate a secure password "
            "instantly. Generation happens locally and nothing is stored or transmitted."
        ),
        "faqs": [
            ("Are the generated passwords stored anywhere?",
             "No. Each password is generated in your browser session and is never saved or sent anywhere, so it stays private."),
            ("What makes a strong password?",
             "Length and randomness. Aim for at least 16 characters mixing upper- and lower-case letters, digits and symbols — all of which this tool can include."),
        ],
    },
    "base64-encoder": {
        "about": (
            "Base64 Encoder converts text into a Base64 string — a safe way to embed data in URLs, JSON, "
            "HTML, email and config files where certain characters would otherwise break things.\n\n"
            "Paste your text, encode it instantly, and copy the result. Free, private and runs entirely "
            "in your session."
        ),
        "faqs": [
            ("What is Base64 used for?",
             "Base64 represents binary or text data using a safe set of characters, so it can be transmitted in places that only allow plain text — like data URIs, JWTs and email attachments."),
            ("Is Base64 the same as encryption?",
             "No. Base64 is encoding, not encryption — it is easily reversible and provides no security. Use it for transport, not to hide secrets."),
        ],
    },
    "blank-image-generator": {
        "about": (
            "Blank Image Generator makes plain white, black or solid color images at the exact pixel size "
            "each platform asks for, including Facebook, X, Instagram, Pinterest, Reddit, YouTube, LinkedIn, "
            "WordPress, Shopify, Wix and Weebly. You can also add movable text, logos and pictures, produce "
            "up to 50 numbered placeholder images in one go, and create sample files of an exact size for "
            "testing upload limits.\n\n"
            "Every image and file is built on your device. Nothing you add is sent to a server."
        ),
        "features": [
            "More than 200 ready-made sizes with search, plus custom sizes up to 8000 pixels",
            "Download as PNG, JPG, WebP, GIF, BMP, TIFF, ICO, SVG, PSD or PDF",
            "Text styles with 3D, outline, glow and gradient effects",
            "Logos and pictures with adjustable size, rotation and opacity",
            "Numbered sets using digits, words, Roman numerals or letters, with borders and logos",
            "Test files from 1 KB to 50 MB in image, PDF, text, ZIP and audio formats",
            "Undo, redo, reset, copy and full-size preview",
        ],
        "faqs": [
            ("Are my images uploaded anywhere?",
             "No. The images, logos and files are created and saved inside your browser. They never leave your device."),
            ("How do I download a plain white image?",
             "Choose Blank image, pick a size, leave the color on white and select Download. Choose another color at any time."),
            ("Which sizes should I use for social media?",
             "Pick the platform and the image type and the recommended size is filled in for you. Platforms change their "
             "sizes from time to time, so check the platform's own help page for anything critical."),
            ("How does the large test file reach an exact size?",
             "The tool makes a real, valid file and then adds unused data inside it until it reaches the size you asked "
             "for, to the byte. It opens normally and is useful for testing upload limits."),
            ("Can I open the PSD in Photoshop?",
             "Yes. The PSD is a standard flattened RGB file, so it opens as a single layer."),
            ("Why is a format greyed out?",
             "Some browsers cannot save every format. If AVIF or WebP is not available in your browser, the option is switched off."),
        ],
    },
    "file-guard": {
        "about": (
            "FileGuard looks inside a file before you open it. Add PDFs, Word, Excel and PowerPoint files, "
            "OpenDocument files, web pages, text files and images, and it reads their structure without running "
            "anything in them. It reports warning signs such as scripts and auto-run actions in PDFs, macros and "
            "remote templates in Office files, hidden or misleading links, script in SVG images, and files that "
            "pretend to be a different type.\n\n"
            "Each file gets a result: safe indicators, suspicious, malicious indicators, or unknown when it could "
            "not be checked fully. Open a file to see every finding, its checksums and its metadata, view it "
            "safely, and save or download a report. You can check up to 50 files at a time.\n\n"
            "Everything is inspected in your browser and nothing is uploaded."
        ),
        "faqs": [
            ("Is FileGuard an antivirus?",
             "No. It inspects a file's structure for warning signs, and compares its checksum with a known-bad "
             "list that you can add to. A clean result is not a guarantee. If a file is unexpected or comes from someone you do "
             "not know, scan it with up-to-date antivirus software as well."),
            ("Are my files uploaded?",
             "No. Files are read and inspected inside your browser and never leave your device."),
            ("Which files can it check?",
             "PDFs, Office and OpenDocument files, web pages, text and data files, and common image formats. "
             "Formats are identified from their content, not their name. Older DOC, XLS and PPT files, HEIC, RAW, "
             "PSD and EPS get a more limited inspection, and video files are not accepted."),
        ],
    },
    "sample-document-generator": {
        "about": (
            "Sample Document Generator creates realistic test files in 20 formats, including PDF, Word, Excel, "
            "PowerPoint, OpenDocument, CSV, JSON, XML, HTML, RTF, text and common image formats. Pick a format "
            "and a template, adjust the content, and set an exact file size when you need to test upload limits, "
            "previews, validation or performance.\n\n"
            "You can also generate a batch of up to 50 files at once, make deliberately broken files to test "
            "error handling, and check each file's preview and details before you download it.\n\n"
            "Files are created in your browser. Nothing you type or generate is uploaded."
        ),
        "faqs": [
            ("Can I make a file of an exact size?",
             "Yes. Set the size you need, up to 50 MB, and the file is padded to that size while staying a valid "
             "file that opens normally."),
            ("What are the negative samples?",
             "They are intentionally invalid or unusual files, such as an empty or truncated file, for testing how "
             "an app handles bad uploads."),
            ("Does it need an internet connection?",
             "Most formats are built entirely in your browser. PowerPoint and older Excel files need a small "
             "open-source library, which is downloaded from a CDN the first time you use those formats."),
        ],
    },
    "anchor-text-extractor": {
        "about": (
            "Anchor Text Extractor lists every link in your content with its anchor text and destination. Upload "
            "PDF, Word, Excel, CSV, HTML, Markdown, RTF, JSON, XML or text files, paste content from a web page, "
            "Word or Google Docs, or add a published Google Sheet or Google Doc link. It finds real hyperlinks "
            "with their anchor text, naked URLs typed as plain text, image links and email links.\n\n"
            "Search, filter, sort and group the results, spot duplicate URLs, see the domains you link to, and "
            "check whether each URL still works. Export the list as CSV, Excel, JSON, text, HTML or PDF.\n\n"
            "Documents are read in your browser and never uploaded. Only the URL check and fetching a published "
            "document contact those addresses, and only when you ask."
        ),
        "faqs": [
            ("What is a naked URL?",
             "A web address written out as plain text, such as example.com, rather than a word or phrase linked to it."),
            ("Can it read links from a PDF?",
             "Yes. It reads the clickable links in a PDF and also finds web addresses written in its text."),
            ("Why are some pasted links missing?",
             "Links survive only when the clipboard carries them. Copy from the page or document itself rather than "
             "from a plain-text source, and paste into the paste editor."),
        ],
    },
    "author-dashboard": {
        "about": (
            "Author Dashboard brings the price lists your authors share as Google Sheets into one place. Add each "
            "sheet once, and search any website to see every author who offers it, with prices converted to your "
            "currency and the lowest first.\n\n"
            "Filter by price, DA, PA, DR, UR, traffic, country, category or any other column, switch between table, "
            "card and sheet views, and change a value when an author quotes you a different price. Add your "
            "company details and logo, then download the list as an Excel, PDF, Word or CSV file with your "
            "branding at the top. Sheets can sync automatically to stay up to date.\n\n"
            "Your sheets, settings and branding are kept in your browser. The dashboard reads the sheets directly "
            "from Google and the exchange rates from public rate services."
        ),
        "faqs": [
            ("How do I add a sheet?",
             "Share the Google Sheet so anyone with the link can view it, or publish it to the web, then paste its "
             "link into Data sources. You can add a name before the link, such as Author A | link."),
            ("Which column is used as the price?",
             "The dashboard recognises common column names for the website, price, DA, PA and other metrics. The "
             "Guide lists them and includes an example sheet you can copy."),
            ("Where do the exchange rates come from?",
             "From ExchangeRate-API, with Currency-API as a fallback. The Currency rates page shows when they were "
             "last updated and lets you refresh them."),
        ],
    },
}


# --- Generated fallbacks ----------------------------------------------------


def _is_file_tool(tool: ToolConfig) -> bool:
    return tool.input_kind == InputKind.file


def _privacy_sentence(tool: ToolConfig) -> str:
    if getattr(tool, "client_side", False):
        return ("This tool runs entirely in your browser — your files never leave your device "
                "and nothing is ever uploaded to our servers.")
    if _is_file_tool(tool):
        return ("Your uploaded files are processed during your session and are automatically deleted "
                "within 10 minutes — we never store your files or any personal data.")
    return "Your input is processed securely in your session and is never stored on our servers."


def _formats_phrase(tool: ToolConfig) -> str:
    if not tool.accepted_extensions:
        return ""
    exts = ", ".join(e.upper() for e in tool.accepted_extensions)
    return exts


def gen_about(tool: ToolConfig) -> str:
    label = CATEGORY_LABELS.get(tool.category, "online")
    desc = tool.description.rstrip(".")
    kw = ", ".join(tool.seo_keywords[:3]) if tool.seo_keywords else ""
    formats = _formats_phrase(tool)

    p1 = (f"{tool.name} is a free online {label} tool that lets you {desc[0].lower()}{desc[1:]}. "
          "It runs entirely in your web browser, so there is nothing to download or install and you "
          "never need to create an account.")
    if formats:
        p1 += f" It supports {formats} files."

    p2_bits = ["Simply open the tool, add your content, and get your result in seconds."]
    if tool.supports_multi_upload:
        p2_bits.append("You can process several files in one go to save time.")
    if tool.supports_preview:
        p2_bits.append("A live preview lets you check the result before you download it.")
    p2 = " ".join(p2_bits)

    p3 = (f"{tool.name} is 100% free with no limits, no watermarks and no sign-up. "
          + _privacy_sentence(tool)
          + (f" Popular searches for this tool include {kw}." if kw else ""))

    return "\n\n".join([p1, p2, p3])


def gen_features(tool: ToolConfig) -> list[str]:
    feats = ["100% free with no usage limits", "Works in any browser — nothing to install"]
    if _is_file_tool(tool):
        feats.append("Drag & drop, click, or paste to upload")
    if tool.supports_multi_upload:
        feats.append("Batch process multiple files at once")
    if tool.supports_preview:
        feats.append("Instant live preview of your result")
    if tool.supports_zip_download:
        feats.append("Download all results together as a ZIP")
    formats = _formats_phrase(tool)
    if formats:
        feats.append(f"Supports {formats}")
    if _is_file_tool(tool):
        feats.append("No watermark added to your files")
    feats.append("Mobile, tablet and desktop friendly")
    return feats


def gen_benefits(tool: ToolConfig) -> list[str]:
    return [
        "Save time with fast, one-click processing",
        "No software, no registration and no email required",
        ("Your files stay private and auto-delete within 10 minutes"
         if _is_file_tool(tool) else "Your data stays private — nothing is stored"),
        "Completely free, with no hidden costs or watermarks",
        "Use it anywhere, on any device with a browser",
    ]


def gen_faqs(tool: ToolConfig) -> list[tuple[str, str]]:
    faqs: list[tuple[str, str]] = [
        (f"Is {tool.name} free to use?",
         f"Yes, {tool.name} is completely free with no usage limits, no watermarks and no sign-up required."),
        ("Do I need to install software or create an account?",
         "No. The tool runs entirely in your web browser — there is nothing to download and no account to create."),
    ]
    if _is_file_tool(tool):
        faqs.append(("Are my files safe and private?", _privacy_sentence(tool)))
        cap = getattr(tool, "max_upload_mb", None) or 50
        faqs.append(("Is there a file size limit?",
                     f"You can upload files up to {cap} MB each."))
        formats = _formats_phrase(tool)
        if formats:
            faqs.append((f"Which file formats does {tool.name} support?",
                         f"{tool.name} supports {formats} files."))
    else:
        faqs.append(("Is my data stored or shared?",
                     "No. Your input is processed securely in your session and is never stored or shared."))
    if tool.how_to_use:
        steps = "; ".join(s.lower() for s in tool.how_to_use)
        faqs.append((f"How do I use {tool.name}?",
                     f"It takes just a few steps: {steps}."))
    faqs.append((f"Does {tool.name} work on mobile and Mac/Windows?",
                 "Yes. It works in any modern browser on phones, tablets, Windows, macOS and Linux."))
    return faqs


# --- Public resolver --------------------------------------------------------


def enrich(tool: ToolConfig) -> dict:
    """Return the SEO content block for a tool, merging hand-written and generated content."""
    rich = RICH.get(tool.slug, {})
    about = rich.get("about") or gen_about(tool)

    # FAQs: hand-written ones first, then generated, deduped by question.
    seen: set[str] = set()
    faqs: list[dict] = []
    for q, a in list(rich.get("faqs", [])) + gen_faqs(tool):
        key = q.strip().lower()
        if key in seen:
            continue
        seen.add(key)
        faqs.append({"question": q, "answer": a})

    return {
        "about": about,
        "features": rich.get("features") or gen_features(tool),
        "benefits": rich.get("benefits") or gen_benefits(tool),
        "faqs": faqs,
    }
