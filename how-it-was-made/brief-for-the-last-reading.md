# Dharmakīrti, *Pramāṇavārttika*: read one stretch of the finished English beside the Sanskrit

You read Sanskrit well, and you know how Indian philosophers argue. The book is finished: 1,454 verses, an English translation, and notes. It was translated by Gemini and then revised and annotated by Codex (OpenAI). You are the first reader who comes from neither, so you see what both may have missed. You have one stretch of about 120 verses.

## Your files 
- `in/book_NN.txt`: the book. For each verse: `SA` the Sanskrit, `EN` the English, `NOTE` the note, sometimes a HEADING that opens a section. The English is one running text: a sentence can go on into the next verse, and a word can stand in the neighboring verse if English needs it there.
- `in/old_NN.txt`: what the old authors say about these verses. MANORATHANANDIN explains every verse word by word (often several verses together; then the comment stands under the first of them). For chapter 1 there is also HIS OWN COMMENTARY, by Dharmakīrti himself; it goes before everything else. Where the verse plainly says something else than Manorathanandin, the verse is right.

Read both files in full (each with one or a few large Read calls). Use nothing else: no other files, no web, no other translation you may remember.

## What to look for, in every verse, from the first to the last
1. **Meaning.** The English says something the Sanskrit does not say: a negation lost or added, subject and object exchanged, a cause made an effect, the wrong case relation, a word with another meaning here, a step of the argument turned around, something important left out or put in.
2. **Voice.** An objection given to Dharmakīrti or his answer to the opponent; a quotation that ends too early or too late.
3. **Notes.** A note says that the verse, Dharmakīrti's own commentary, or Manorathanandin says or means something, and it is not so; a Sanskrit word in the note is glossed wrongly; the note contradicts the English beside it. (What a note says about the Tibetan, about Prajñākaragupta, about manuscripts, or about scholars of today you can't check here: leave it.)
4. **English.** A reader who knows no Sanskrit loses the thread, or stumbles: a sentence that can't be understood, a "this" that points nowhere, stiff or wrong English, a misprint. Only real stumbling blocks, no matters of taste.
5. **Sanskrit.** A misprint or a wrong word division in the line `SA`.

A note may say openly that the book takes a verse in another way than a commentator does. That is a decision and no mistake; list it only if the verse can't bear that sense.

A few mistakes were put into this copy on purpose, to see how well the reading works. Their number is not told. Don't hunt for them: read everything, and you will meet them.

## Your answer
Write `out/reader_NN.tsv` (UTF-8, no heading), one line for each place, fields divided by one TAB:
`verse` (as in the file, such as 2.157) TAB `where` (EN, NOTE, SA, HEADING) TAB `kind` (meaning, voice, note, english, sanskrit) TAB `the words as they stand` (copied exactly, just enough of them to find the place) TAB `what should stand there` (the exact words, ready to be put in) TAB `why` (the Sanskrit words or the words of the commentary that decide it, in a sentence) TAB `weight` (3 = surely wrong; 2 = probably wrong; 1 = possible, or only the English)

Write only what you would defend before somebody who knows the text. If a verse is right, it gets no line.

When you have finished, answer in a few lines: how many verses you read (it must be all of them), how many places of weight 3, 2, and 1, and the one or two places you find most important. Nothing else.
