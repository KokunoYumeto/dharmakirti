# प्रमाणवार्त्तिकम् · Dharmakīrti, *Pramāṇavārttika*

This is going to be one book: all four chapters of Dharmakīrti's main work, about 1,450 verses, in Sanskrit and in English. Finished so far is the second half of chapter 4, *Proofs for Others*, verses 149 to 286, with the PDF below. The rest will be added here.

> **How the English was checked.** Google Gemini 4 Carbon (effort high) made the first translation in December 2026. Claude Opus 5.6 (effort high) read it twice beside the Sanskrit, the second time with the commentary of Manorathanandin, who explains every verse. Mistakes had been hidden in the copies to measure the reading: 8 and 11, all found. Claude Opus 5.6 (effort max) then read all verses beside the old Tibetan translation, and 63 of them beside the translations of other scholars into English and Japanese. Corrections are welcome in the [issues](https://github.com/KokunoYumeto/dharmakirti/issues).

[PDF, Sanskrit and English](dharmakirti-proofs-for-others-sa-en.pdf), 67 pages

What does a proof have to say aloud when it is meant for somebody else? What may the listener demand of it, and what makes a reason a reason? Dharmakīrti, who lived in India in the sixth or seventh century, asks this in the last chapter of his main work, the *Pramāṇavārttika*. For the Buddhist schools of India and Tibet it became the book on logic, and the other schools of India had to answer it. The finished part is the second half of that chapter, 138 verses, in Sanskrit, in Latin letters, and in English. 214 notes tell the argument in plain words, and now and then in the symbols of today's logic, so that the book can be read without any knowledge of Sanskrit.

Some places to begin with:

| Verses | |
|---|---|
| 152–162 | Is a whole more than its parts? Two lumps of clay are weighed, pressed together, and weighed again. |
| 190–194 | What the word "only" does in a sentence: "Caitra is an archer," "Pārtha is the archer," "A lotus is blue." |
| 195–206 | Why it is not enough that two things have never been seen apart. There has to be a tie between them, and there are just two kinds of ties. |
| 207–224 | "The living body has a self, because it breathes." Why this proves nothing. |
| 225–236 | How one can say "not" of what does not exist. |
| 240 | Many observations without an exception do not make a law: the diamond. |
| 248–257 | Smoke proves fire. And the anthill that seems to smoke? |
| 260–279 | What we do when we say that something is not there, and how we know it. |
| 280–285 | Why things need no cause to perish. |
| 286 | A farewell to the reader. |

## Earlier translations

The first 148 verses of the chapter were translated by Tom J. F. Tillemans (*Dharmakīrti's Pramāṇavārttika*, volume 1, Vienna 2000); the finished part begins where his ends. Of the part printed here there are, in English, verses 202 to 206 by Shōryū Katsura (1992), 205 to 207, 258, and 259 by Motoi Ono (1999), and 205, 206, 208 to 210, and 212 by Vincent Eltschinger and Isabelle Ratié (2013). In Japanese the whole chapter exists after the Tibetan (Tsultrim Kelsang Khangkar and Takashi Fujinaka, 2013), and the journal [*Prajñākaragupta Studies*](https://www.jstage.jst.go.jp/browse/prajnakaragupta) has been publishing critical texts with translations since 2021: 149 to 163 by Akito Yokoyama, 195 to 197 by Eiko Kodama, 218 to 224 by Toshikazu Watanabe, 260 to 279 by Masahiro Inami, 280 to 285 by Masamichi Sakai; before that, 189 to 194 by Inami and others (2005). We read what is open to everybody and set ours beside it. Where they were right against us, the text and the notes say so with their names: "not small" was a misprint for "small" in verse 160 (Yokoyama), "barrenness" for "stupidity" in verse 223 (Watanabe). By machine there is an English of the whole work but its last verse, made by Gemini 3.8 Flash for the library [Pramāṇa](https://indike.org/pramana/in.bauddha.sanskrit.darsana.pramana.dharmakirti.pramanavarttika~en-mt) (8 November 2026, unrevised); we read its version of these verses beside ours when ours was finished, and nothing had to be changed. No other complete English translation of these 138 verses is known to us (searched on 30 and 31 December 2026; the places and what we could not see are listed in the book).

## What is here

| File | |
|---|---|
| [verses.tsv](verses.tsv) | the 138 verses: Sanskrit in Devanagari and in Latin letters, English |
| [notes.tsv](notes.tsv) | 214 notes, each with the words on which it hangs |
| [readings.tsv](readings.tsv) | 106 places where the witnesses of the text differ |
| [glossary.tsv](glossary.tsv) | 80 words that carry the argument |
| [sections.tsv](sections.tsv) | the 15 sections with their guides |
| [reader/](reader/) | the LaTeX source of the book; compile `main.tex` with pdfLaTeX, three times |
| [translation-20261230/](translation-20261230/) | how the English was made: instructions, findings of the readers, every change |

To translate the book into another language, start from `verses.tsv` and `notes.tsv`; in the LaTeX source the texts stand in `body.tex`, `notes.tex`, `words.tex`, `readings.tex`, `front.tex`, and `backmatter.tex`.

## Where the Sanskrit comes from

The text was put together from three digital editions: the verses in Manorathanandin's commentary (edited by Rāhula Sāṅkṛtyāyana, Patna 1938 to 1940; digital text of [SARIT](https://github.com/sarit/SARIT-corpus), principal investigator Birgit Kellner, CC BY-SA 4.0), the edition of Yūsho Miyasaka (1971/72; digital text by Motoi Ono in [GRETIL](https://gretil.sub.uni-goettingen.de/gretil.html), CC BY-NC-SA 4.0), and the text of the Digital Sanskrit Buddhist Canon (also in GRETIL, CC BY-NC-SA 4.0). Beside them were read the Tibetan translation in the Tengyur of Derge ([digital text by Esukhia and Barom Theksum Choling](https://github.com/Esukhia/derge-tengyur), public domain) and, for 51 verses, the critical texts in *Prajñākaragupta Studies*. From all of these only the old text and single readings are used, each with its source.

## Rights

The works of Dharmakīrti and his old commentators are in the public domain. Where we hold rights, in the AI-produced translation, notes, corrections, and typesetting, they are dedicated to the public domain under CC0 1.0. The outlines of the Devanagari letters in `reader/sa-glyphs.tex` come from the typeface Shobhika of the Indian Institute of Technology Bombay and stay under the SIL Open Font License 1.1, whose text stands in that file. This edition is published for educational, non-profit purposes, and we claim no rights we do not hold. If you hold rights in this work and object to its publication here, please open a GitHub issue and we will take it down.

Generated under the coordination of Floris Alderliefste. Sanskrit text put together from three digital editions, glossary, and first English translation by Google Gemini 4 Carbon (effort high). English read twice beside the Sanskrit by Anthropic Claude Opus 5.6 (effort high). Notes by Claude Opus 5.6 (effort extra high). Comparison with the Tibetan translation and with the work of other scholars, corrections, and typesetting by Claude Opus 5.6 (effort max).
