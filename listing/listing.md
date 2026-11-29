# KDP listing data (paperback)

Copy these into the KDP "Paperback Details", "Content" and "Rights & Pricing" pages.
The same text is in `listing.json` (for copy/paste) and the description as KDP-ready HTML in `description.html`.

## Title & author
- **Title:** The Peace Dove of Class 3-B
- **Subtitle:** An Anime & Manga Story Coloring Book for Kids Ages 6-10 About Friendship and Peace at School
  - contains the buyer words: anime, manga, coloring book, kids, friendship (title + subtitle = 121 characters, KDP limit 200)
  - must match the cover and title page exactly (it does)
- **Series:** none for now (add "The Peace Dove of Class 3-B" series when book 2 exists)
- **Edition:** 1
- **Author:** Little Dove Studio  <- placeholder pen name, change in `story/book.json` and rebuild before publishing
- **Contributors:** none

## Description
See `description.html` (paste into the KDP description box). Plain version:

**Give your child a story to love and 30 pictures to bring to life!**

When a mysterious mess splits Class 3-B into two angry teams, best friends Kenta and Aiko decide to do something brave: listen to everyone. With a feather, some tiny footprints and a lot of kindness, they solve the mystery, help their classmates say sorry, and bring the whole class back together, with a little help from a white dove named Olive.

This is a real story you color as you read. Every page has a picture drawn in a bold, classic anime and manga style and two easy lines of story underneath.

Inside this book:
- 30 original story scenes with a beginning, middle and end
- The same six classmates on every page: Kenta, Aiko, Daichi, Yumi, Sho and Nana
- Two short, easy-to-read lines under every picture, written for ages 6-10
- Single-sided pages: every picture has a blank back, so markers won't ruin the next scene
- Bold, clean lines and roomy coloring spaces. Every page was checked by hand
- Peace and friendship symbols to find: doves, olive branches, handshakes and holding hands
- Bonus "This Book Belongs To" page and a Color Test Page for crayons, pencils and markers
- Large 8.5 x 11 inch pages with a glossy cover

A gentle way to talk about listening, saying sorry and working together. A great gift for birthdays, holidays, classrooms and young anime fans.

## 7 keywords (backend)
Amazon's search-bar suggestions could not be read (amazon.com blocks AI agents), so these come from Google autocomplete and competitor titles. They avoid words already in the title/subtitle (Amazon indexes those anyway) and contain no brand names. **Check each one in the Amazon search bar before publishing.**

1. `boys and girls gift for 7 8 9 year olds`
2. `kawaii cute japanese cartoon art activity pages`
3. `kindness sharing teamwork social emotional skills`
4. `early reader picture storybook grades 1 2 3 4`
5. `shonen otaku fan drawing pages for children`
6. `classroom conflict resolution listening skills`
7. `birthday christmas easter basket stuffer present`

## Categories (3, lower competition first)
Competition could not be measured on Amazon directly; ordering is from the market research (the broad coloring-book category is dominated by big brands).
1. Children's Books > Growing Up & Facts of Life > Friendship, Social Skills & School Life > Friendship
2. Children's Books > Growing Up & Facts of Life > Friendship, Social Skills & School Life > School
3. Children's Books > Activities, Crafts & Games > Activity Books > Coloring Books (most relevant; more competition)

BISAC equivalents: JUV039060 (Social Themes / Friendship), JUV035000 (School & Education), JUV054010 (Activity Books / Coloring).

## Audience
- **Reading age:** 6 to 10 years
- **Sexually explicit content:** No
- **Low-content book:** No (it has a written story)
- **Large print:** No

## Print settings (for step 2: upload)
- ISBN: free KDP ISBN
- Ink & paper: black & white interior, white paper
- Trim: 8.5 x 11 in; Bleed: No bleed; Cover finish: Glossy
- Files: `print/interior.pdf`, `print/cover.pdf`
- AI content question: text = AI-generated, images = AI-generated (answer honestly)
- Price: $9.99 on amazon.com, all marketplaces enabled
- Expected print cost $2.84 -> royalty about $3.15 per copy at $9.99 (60%)
