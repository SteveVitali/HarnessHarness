# As-posted texts

This directory records each launch post exactly as the operator posted it.
It is append-only: a file is added once and never edited, and a later
change to a post (a correction reply, for example) is a new file.

One file per post or thread, named `<YYYY-MM-DD>-<channel>.md`, where the
channel is `hn`, `x`, `reddit` or `hf`. Each file holds:

- the channel, the URL of the post and its UTC time;
- the text as posted, unedited, in a fenced block (an X thread's posts
  separated by lines holding only `---`);
- for each image, the kit image record and slot it came from;
- the claims-trace record for this text, run when the file is committed.

The operator supplies the texts; an agent may commit them on the
operator's instruction. The files are not written before posting, and no
file here is a draft.
