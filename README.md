# प्रमाणवार्त्तिकम् · Dharmakīrti, *Pramāṇavārttika*

All four chapters of Dharmakīrti's main work, in Sanskrit and in English: 1,452 verses, and two more from a commentary that older counts include.

[**Read the book (PDF, 393 pages)**](dharmakirti-pramanavarttika-sa-en.pdf)

> **An edition made by AI, not yet fully reviewed by a human reader.** Google Gemini 4 Carbon (effort high) made the first English translation. OpenAI Codex, GPT-6.3 Astra (effort ultra), worded every verse anew against the Sanskrit, the old commentaries, and the Tibetan, compared the result with earlier translations, and wrote the notes. Claude Opus 5.6 put the Sanskrit text together at the beginning (effort max) and read the finished book at the end (effort high, decisions at effort max): 36 mistakes had been hidden in the copies for this reading, and all were found. [How the edition was made](how-it-was-made/) has the steps, the first translation, every change, and the findings. Corrections are welcome in the [issues](https://github.com/KokunoYumeto/dharmakirti/issues).

Dharmakīrti lived in India in the sixth or seventh century. He asks when we may trust what we think: what we see when we see blue, what a word like "cow" stands for if no two cows are the same, when one thing proves another, whom we can rely on in matters that nobody can see, and how much of an argument has to be said aloud to convince somebody else. For the Buddhist schools of India and Tibet his book became the book on logic and knowledge, and the other schools of India had to answer it.

| Chapter | Verses | What it is about |
|---|---|---|
| I. Inference for oneself | 340 | three kinds of reasons; why smoke proves fire; what words refer to; whether the Veda can be authoritative because nobody wrote it |
| II. Establishing a means of knowledge | 285 | what makes somebody a person to rely on; whether mind depends on the body; the four truths |
| III. Perception | 539 | two kinds of things to be known; seeing without words; whether cognition knows itself |
| IV. Inference for others | 286 | what a thesis is; what a proof has to say; the tie between a reason and what it proves |

Some places to begin with: I.1–38 (why smoke proves fire), II.33 (the vultures), II.88–90 (can atoms touch?), III.57–58 (two people run after a gleam), III.327–332 (light, and knowing that one knows), IV.190–194 (what the word "only" does), IV.253–257 (smoke, and the anthill that seems to smoke).

## Earlier translations

Large parts of the work have been translated by scholars, often with much more of the commentaries than is given here. In English: I.1–38 with Dharmakīrti's own commentary by Richard P. Hayes and Brendan S. Gillon (1991) and by Gillon and Hayes (2008); I.1–51 by Satkari Mookerjee and Hojun Nagasaki (1964); I.40–91 by Vincent Eltschinger, John Taber, Michael Torsten Much, and Isabelle Ratié (2018); I.312–340 by Eltschinger, Helmut Krasser, and Taber (2012); chapters I and II with Gorampa's commentary by Gavin Kilty; chapter II by Masatoshi Nagatomi (dissertation, 1957) and, as rGyal tshab rje explains it, by Roger R. Jackson (1993); II.1–57 by Hayes (draft, 2004); II.34–72 by Eli Franco (1997); II.190–216 by Cristina Pecchia (2015); much of II.220–257 by Eltschinger and Ratié (2013); passages from chapters I to III, among them III.194–224, by John D. Dunne (2004); III.1–63 by Franco and Miyako Notake (2014); III.239–248 and III.288–366 by Alexander Yiannopoulos and Dunne (2020); III.425–484 by King Chung Lo (2018); IV.1–148 by Tom J. F. Tillemans (2000). In French: I.213–268 by Eltschinger (2007). In Japanese: chapter III by Hiromasa Tosaki (1979 and 1985), and all four chapters with rGyal tshab's commentary by Tsultrim Kelsang Khangkar and Takashi Fujinaka. By machine there is an English of the whole in the library [Pramāṇa](https://indike.org/pramana/in.bauddha.sanskrit.darsana.pramana.dharmakirti.pramanavarttika~en-mt) (Gemini 3.8 Flash, 8 November 2026, unrevised). The book has a chapter that says for each passage who translated it and which of these works we could read beside ours; [studies.tsv](studies.tsv) lists 177 translations and studies with links.

## What is here

| File | |
|---|---|
| [dharmakirti-pramanavarttika-sa-en.pdf](dharmakirti-pramanavarttika-sa-en.pdf) | the book: reading guide, Sanskrit in Devanagari and in Latin letters, English, 1,314 notes, glossary, earlier translations, sources. Every verse is linked to its translation and its note, and back |
| [verses.tsv](verses.tsv) | all verses: Sanskrit, transliteration, English |
| [notes.tsv](notes.tsv) | the notes |
| [glossary.tsv](glossary.tsv) | 282 entries with the verses in which the words can be tested |
| [readings.tsv](readings.tsv) | the 318 lines in which our Sanskrit leaves the electronic text from which it started, each with its source |
| [studies.tsv](studies.tsv) | translations and studies, with what each has |
| [reader/](reader/) | the LaTeX source; compile `main.tex` with pdfLaTeX, three times |
| [how-it-was-made/](how-it-was-made/) | the record of the work |
| [proofs-for-others/](proofs-for-others/) | the first part, published in December 2026: chapter IV, verses 149 to 286, with its own notes ([PDF](dharmakirti-proofs-for-others-sa-en.pdf)). The book above replaces it |

To translate the book into another language, start from `verses.tsv` and `notes.tsv`, or from the files in `reader/`; the last chapter of the book explains how.

## Where the Sanskrit comes from

The starting points are two electronic texts by Motoi Ono in [GRETIL](https://gretil.sub.uni-goettingen.de/gretil.html): chapter I with the author's own commentary after Raniero Gnoli (Rome 1960), and chapters II to IV after Yūsho Miyasaka (1971–72). Beside them stood the text of the Digital Sanskrit Buddhist Canon (also in GRETIL), the commentaries of Manorathanandin, Karṇakagomin, and Prajñākaragupta (edited by Rāhula Sāṅkṛtyāyana; electronic texts of [SARIT](https://github.com/sarit/SARIT-corpus), principal investigator Birgit Kellner), twenty-seven later Sanskrit works in which quotations were looked for, and the Tibetan translation in the Tengyur of Derge ([electronic text by Esukhia and Barom Theksum Choling](https://github.com/Esukhia/derge-tengyur)). Of the 2,912 half verses, 2,594 have the letters of Ono's texts. At twelve places a word comes to us through a modern scholar, who is named in the note, and seven readings are our own conjectures.

## Rights

The works of Dharmakīrti and his old commentators are in the public domain. Where we hold rights, in the AI-produced editing, translation, notes, corrections, and typesetting, they are dedicated to the public domain under CC0 1.0. The electronic texts named above have licenses of their own (GRETIL: CC BY-NC-SA 4.0; SARIT: CC BY-SA 4.0), which cover what their makers added to the old words; none of that is reproduced here. The outlines of the Devanagari letters in `reader/sa-glyphs.tex` come from the typeface Shobhika of the Indian Institute of Technology Bombay and stay under the SIL Open Font License 1.1, whose text stands in that file. This edition is published for educational, non-profit purposes, and we claim no rights we do not hold. If you hold rights in this work and object to its publication here, please open a GitHub issue and we will take it down.
