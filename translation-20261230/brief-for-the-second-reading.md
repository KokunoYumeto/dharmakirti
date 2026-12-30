# Dharmakīrti, *Pramāṇavārttika* IV.149–286: the English beside Manorathanandin's commentary

The English was made by Google Gemini 4 Carbon and read once beside the verses alone. That reading missed that verse 154 has its condition the wrong way round, which the commentary shows at once. So the whole is read again, now with the commentary. After you it is printed, Sanskrit and English together. No English translation of these verses exists.

**Your file:** `in_K.txt`. For each verse: the Sanskrit, the English, the notes that will be printed, and Manorathanandin's commentary (SARIT's text, transliterated by program; `{note: …}` are Vibhūticandra's marginal notes, `{rdg: …}` variants; the text has small slips of the print).

**For every verse,** in order:
1. Construe the verse as the commentary construes it: which words belong together, what is condition and what consequence, who is speaking (the opponent or Dharmakīrti), what a pronoun means, what is supplied. Then read the English. Report every place where the English says something else, has the logic reversed, gives the words to the wrong speaker, or leaves a step unclear that the commentary makes clear.
2. Where the English cannot be followed by a reader who knows logic but no Sanskrit, propose wording that can, close to the verse. Words that the verse does not have but needs may be supplied from the commentary; mark them with square brackets.
3. A word or a sentence that is mentioned or quoted stands in double quotation marks ("…"). Report where they are missing or not closed.
4. The same term has the same English in all verses, unless the sense differs.
5. The notes: a statement about what Manorathanandin says is checked on the commentary beside it. Report it if it is not there or says something else; also a misquoted Sanskrit word.
A few mistakes were put into the English on purpose; report whatever is wrong, you need not tell the kinds apart. If you disagree with the commentary itself, say so in the reason, and keep the commentary's sense in the English.

**Write** `out_K.tsv` in the same folder, tab-separated, first line: verse, kind, weight, original words, English now, proposed English, reason
Kinds: sense, speaker, unclear, quotation, term, note. Weight: 1 changes what the text says, 2 should be changed, 3 a matter of taste (few). "English now" is copied exactly from the file, long enough to stand there once; "proposed English" replaces exactly those words. The reason names the words of the commentary that show it.
**Append after every six verses,** so that nothing is lost if you are stopped. Do not make findings to fill a page: a verse that is right needs no line.

Change nothing else, open no other helper, use no website; the file `key.json` is not for you. At the end one line with verse `END`, and under reason: how many verses you read, what you could not judge, and your opinion of the translation in two sentences. Your answer to me is that line, the number of findings by weight, and the five most important ones.
